#include "shell_linux.c"

static void put_text(TextRun *runs, uint8_t *text, unsigned mode) {
    // 20 rows x 80 visible ASCII characters = 1600 bytes, approximating the
    // 1703-byte BloodMail desktop frame while staying independent of app code.
    const unsigned rows = 20, cols = 80;
    for (unsigned r = 0; r < rows; r++) {
        for (unsigned c = 0; c < cols; c++) {
            text[r * cols + c] = (uint8_t)('a' + ((r * 17 + c * 7) % 26));
        }
        runs[r].rect = (blood_f32x4){ 270.0f, 70.0f + (float)r * 30.0f, 900.0f, 22.0f };
        runs[r].clip = (blood_f32x4){ 0 };
        runs[r].byte_off = r * cols;
        runs[r].byte_len = cols;
        runs[r].size_milli = (uint16_t)(13.0f * 64.0f + 0.5f);
        runs[r].face = 0;
        runs[r].align = 0;
        runs[r].rgba[0] = 235; runs[r].rgba[1] = 235; runs[r].rgba[2] = 235; runs[r].rgba[3] = 255;
        runs[r].shift = (blood_f32x2){ 0 };
        runs[r].loose = 0.0f;
        runs[r].fade_y = 0.0f;
    }
}

static void rect_tris(TriInst *out, float x, float y, float w, float h, blood_f16x4 ink) {
    memset(out, 0, sizeof(TriInst) * 2);
    out[0].a = (blood_f32x2){ x, y }; out[0].b = (blood_f32x2){ x + w, y }; out[0].c = (blood_f32x2){ x, y + h };
    out[1].a = (blood_f32x2){ x + w, y }; out[1].b = (blood_f32x2){ x + w, y + h }; out[1].c = (blood_f32x2){ x, y + h };
    for (unsigned i = 0; i < 2; i++) {
        out[i].ink_a = ink; out[i].ink_b = ink; out[i].ink_c = ink;
        out[i].meta = (blood_u32x4){ 0xffffffffu, 0, 0, 0 };
    }
}

int main(int argc, char **argv) {
    unsigned mode = argc > 1 ? (unsigned)atoi(argv[1]) : 2; // 0 quads, 1 text, 2 both, 3 tris, 4 tris+text
    uint64_t host = blood_linux_open_kind(1280, 800, NULL, 0, UI_WINDOW_STANDARD);
    if (!host) return 1;
    QuadInst quads[4];
    memset(quads, 0, sizeof(quads));
    blood_f16x4 dark = { (_Float16)0.02f, (_Float16)0.02f, (_Float16)0.025f, (_Float16)1.0f };
    blood_f16x4 surface = { (_Float16)0.04f, (_Float16)0.04f, (_Float16)0.05f, (_Float16)1.0f };
    quads[0].rect = (blood_f32x4){ 0, 0, 1280, 53 }; quads[0].fill = dark;
    quads[1].rect = (blood_f32x4){ 65, 53, 196, 747 }; quads[1].fill = surface;
    quads[2].rect = (blood_f32x4){ 262, 53, 396, 747 }; quads[2].fill = surface;
    quads[3].rect = (blood_f32x4){ 664, 53, 616, 747 }; quads[3].fill = dark;
    TextRun runs[20];
    uint8_t text[1600];
    memset(runs, 0, sizeof(runs));
    put_text(runs, text, mode);
    TriInst tris[8];
    rect_tris(&tris[0], 0, 0, 1280, 53, dark);
    rect_tris(&tris[2], 65, 53, 196, 747, surface);
    rect_tris(&tris[4], 262, 53, 396, 747, surface);
    rect_tris(&tris[6], 664, 53, 616, 747, dark);
    unsigned qn = (mode == 0 || mode == 2) ? 4 : 0;
    unsigned tn = (mode == 3 || mode == 4) ? 8 : 0;
    unsigned rn = (mode == 0 || mode == 3) ? 0 : 20;
    HostEvent events[8];
    for (unsigned i = 0; i < 20; ++i) {
        blood_linux_poll(host, 20, events, 8);
        blood_ui_present_frame(host, quads, qn, tris, tn, NULL, 0, runs, rn, text, sizeof(text), NULL, 0, NULL, 0, NULL, 0, 0, 0);
    }
    struct timespec delay = { .tv_sec = 0, .tv_nsec = 650000000L };
    for (unsigned i = 0; i < 20; ++i) {
        nanosleep(&delay, NULL);
        blood_linux_poll(host, 0, events, 8);
        if (!blood_ui_present_frame(host, quads, qn, tris, tn, NULL, 0, runs, rn, text, sizeof(text), NULL, 0, NULL, 0, NULL, 0, 0, 0)) {
            blood_linux_close(host);
            return 2;
        }
    }
    blood_linux_close(host);
    return 0;
}
