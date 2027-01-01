#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <xcb/xcb.h>

int main(int argc, char **argv) {
    if (argc != 7) {
        fprintf(stderr, "usage: %s WINDOW_ID X Y W H THRESHOLD\n", argv[0]);
        return 2;
    }
    xcb_window_t win = (xcb_window_t)strtoul(argv[1], NULL, 0);
    int16_t x = (int16_t)atoi(argv[2]);
    int16_t y = (int16_t)atoi(argv[3]);
    uint16_t w = (uint16_t)atoi(argv[4]);
    uint16_t h = (uint16_t)atoi(argv[5]);
    int threshold = atoi(argv[6]);
    int screen_n = 0;
    xcb_connection_t *c = xcb_connect(NULL, &screen_n);
    if (xcb_connection_has_error(c)) return 3;
    xcb_get_image_cookie_t ck = xcb_get_image(c, XCB_IMAGE_FORMAT_Z_PIXMAP, win, x, y, w, h, UINT32_MAX);
    xcb_generic_error_t *err = NULL;
    xcb_get_image_reply_t *r = xcb_get_image_reply(c, ck, &err);
    if (!r) {
        if (err) free(err);
        xcb_disconnect(c);
        return 4;
    }
    uint8_t *data = xcb_get_image_data(r);
    int len = xcb_get_image_data_length(r);
    int bpp = r->depth == 24 ? 4 : r->depth / 8;
    if (bpp < 3) bpp = 4;
    uint64_t bright = 0;
    for (int i = 0; i + 2 < len; i += bpp) {
        uint8_t b = data[i], g = data[i + 1], rr = data[i + 2];
        uint8_t mx = rr > g ? rr : g;
        if (b > mx) mx = b;
        if ((int)mx > threshold) bright++;
    }
    printf("%lu\n", (unsigned long)bright);
    free(r);
    xcb_disconnect(c);
    return 0;
}
