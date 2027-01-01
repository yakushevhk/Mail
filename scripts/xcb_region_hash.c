// Measurement-only X11 region hasher used by the native input-latency harness.
// It avoids ImageMagick process startup and PNG encode cost. This is still an
// X11 capture upper bound, not compositor frame-present timing.
#include <xcb/xcb.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    if (argc != 6) {
        fprintf(stderr, "usage: %s WINDOW_ID X Y WIDTH HEIGHT\n", argv[0]);
        return 2;
    }
    xcb_window_t win = (xcb_window_t)strtoul(argv[1], NULL, 0);
    int16_t x = (int16_t)atoi(argv[2]);
    int16_t y = (int16_t)atoi(argv[3]);
    uint16_t w = (uint16_t)atoi(argv[4]);
    uint16_t h = (uint16_t)atoi(argv[5]);
    xcb_connection_t *c = xcb_connect(NULL, NULL);
    if (xcb_connection_has_error(c)) return 3;
    xcb_get_image_cookie_t ck = xcb_get_image(c, XCB_IMAGE_FORMAT_Z_PIXMAP, win, x, y, w, h, UINT32_MAX);
    xcb_generic_error_t *err = NULL;
    xcb_get_image_reply_t *r = xcb_get_image_reply(c, ck, &err);
    if (!r) {
        free(err);
        xcb_disconnect(c);
        return 4;
    }
    int len = xcb_get_image_data_length(r);
    uint8_t *data = xcb_get_image_data(r);
    int bpp = r->depth == 24 ? 4 : r->depth / 8;
    if (bpp < 3) bpp = 4;
    uint64_t hash = UINT64_C(14695981039346656037);
    for (int i = 0; i + 2 < len; i += bpp) {
        for (int channel = 0; channel < 3; channel++) {
            hash ^= data[i + channel];
            hash *= UINT64_C(1099511628211);
        }
    }
    printf("%016lx\n", (unsigned long)hash);
    free(r);
    xcb_disconnect(c);
    return 0;
}
