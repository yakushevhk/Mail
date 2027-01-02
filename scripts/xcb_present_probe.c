// Measurement-only X11 Present extension listener. PresentCompleteNotify can
// be the closest server-visible completion signal when the presentation path
// emits it, but the self-test uses xcb_present_notify_msc: it validates event
// selection/wire decoding for a requested MSC notification only, not pixmap
// scanout or compositor frame-present timing.
// Build: cc -O2 scripts/xcb_present_probe.c -o /tmp/xcb-present-probe -lxcb -l:libxcb-present.so.0
#include <xcb/xcb.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef uint32_t xcb_present_event_t;
extern xcb_extension_t xcb_present_id;
extern xcb_void_cookie_t xcb_present_select_input(xcb_connection_t *, xcb_present_event_t, xcb_window_t, uint32_t);
extern xcb_void_cookie_t xcb_present_select_input_checked(xcb_connection_t *, xcb_present_event_t, xcb_window_t, uint32_t);
extern xcb_void_cookie_t xcb_present_notify_msc(xcb_connection_t *, xcb_window_t, uint32_t, uint64_t, uint64_t, uint64_t);

struct present_complete_notify_wire {
    uint8_t response_type;
    uint8_t extension;
    uint16_t sequence;
    uint32_t length;
    uint16_t evtype;
    uint8_t kind;
    uint8_t mode;
    uint32_t eid;
    uint32_t window;
    uint32_t serial;
    uint64_t ust;
    uint64_t msc;
};

static uint64_t mono_us(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000ull + (uint64_t)ts.tv_nsec / 1000ull;
}

int main(int argc, char **argv) {
    if (argc < 2 || argc > 3) {
        fprintf(stderr, "usage: %s WINDOW_ID [MILLISECONDS]\n", argv[0]);
        return 2;
    }
    xcb_window_t win = (xcb_window_t)strtoul(argv[1], NULL, 0);
    int duration_ms = argc == 3 ? atoi(argv[2]) : 10000;
    xcb_connection_t *c = xcb_connect(NULL, NULL);
    if (xcb_connection_has_error(c)) return 3;
    const xcb_query_extension_reply_t *ext = xcb_get_extension_data(c, &xcb_present_id);
    if (!ext || !ext->present) {
        fprintf(stderr, "present extension unavailable\n");
        xcb_disconnect(c);
        return 4;
    }
    xcb_present_event_t eid = xcb_generate_id(c);
    xcb_void_cookie_t select_cookie = xcb_present_select_input_checked(c, eid, win, 2u);
    xcb_generic_error_t *select_error = xcb_request_check(c, select_cookie);
    if (select_error) {
        fprintf(stderr, "present select_input error=%u\n", select_error->error_code);
        free(select_error);
        xcb_disconnect(c);
        return 5;
    }
    if (getenv("PRESENT_PROBE_SELFTEST")) {
        xcb_present_notify_msc(c, win, 424242u, 0u, 1u, 0u);
        xcb_flush(c);
    }
    uint64_t end = mono_us() + (uint64_t)duration_ms * 1000ull;
    int events = 0;
    while (mono_us() < end) {
        xcb_generic_event_t *ev = xcb_poll_for_event(c);
        if (!ev) {
            struct timespec ts = {0, 1000000};
            nanosleep(&ts, NULL);
            continue;
        }
        if ((ev->response_type & 0x7f) == 35) {
            struct present_complete_notify_wire n;
            memcpy(&n, ev, sizeof(n));
            if (n.extension == ext->major_opcode && n.evtype == 1 && n.eid == eid) {
                printf("present-complete-notify serial=%u ust=%llu local=%llu kind=%u mode=%u window=%u\n",
                       n.serial, (unsigned long long)n.ust, (unsigned long long)mono_us(),
                       (unsigned)n.kind, (unsigned)n.mode, (unsigned)n.window);
                fflush(stdout);
                events++;
            }
        }
        free(ev);
    }
    xcb_disconnect(c);
    return events > 0 ? 0 : 1;
}
