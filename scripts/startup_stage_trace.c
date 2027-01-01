// Measurement-only Linux LD_PRELOAD tracer for startup-stage attribution.
// Build example:
//   cc -O2 -shared -fPIC $(pkg-config --cflags freetype2 fontconfig harfbuzz xkbcommon xcb) \
//     scripts/startup_stage_trace.c -o /tmp/bloodmail-stage-trace.so \
//     -lxcb -lwgpu_native -lfontconfig -lfreetype -lharfbuzz -lxkbcommon -ldl -lpthread
// The timestamps use /proc/self/stat plus CLOCK_MONOTONIC. They attribute
// dynamic-library work after exec but are not compositor frame-present timing.
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <stdbool.h>
#include <time.h>
#include <dlfcn.h>
#include <pthread.h>
#include <unistd.h>
#include <xcb/xcb.h>
#include <webgpu/wgpu.h>
#include <fontconfig/fontconfig.h>
#include <ft2build.h>
#include FT_FREETYPE_H
#include <hb.h>
#include <xkbcommon/xkbcommon.h>

static double proc_start_mono = -1.0;
static pthread_mutex_t trace_mu = PTHREAD_MUTEX_INITIALIZER;
static uint64_t hb_shape_count = 0;
static double hb_shape_ms = 0.0;
static uint64_t ft_load_count = 0;
static double ft_load_ms = 0.0;

static double mono_now(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (double)ts.tv_sec + (double)ts.tv_nsec / 1000000000.0;
}

__attribute__((constructor)) static void trace_init(void) {
    FILE *f = fopen("/proc/self/stat", "r");
    if (!f) return;
    char buf[4096];
    size_t n = fread(buf, 1, sizeof(buf) - 1, f);
    fclose(f);
    if (!n) return;
    buf[n] = 0;
    char *rp = strrchr(buf, ')');
    if (!rp) return;
    char *p = rp + 2;
    while (*p && *p != ' ') p++;
    while (*p == ' ') p++;
    int field = 4;
    unsigned long long start_ticks = 0;
    while (*p && field <= 22) {
        char *end = NULL;
        unsigned long long v = strtoull(p, &end, 10);
        if (end == p) break;
        if (field == 22) { start_ticks = v; break; }
        p = end;
        while (*p == ' ') p++;
        field++;
    }
    long hz = sysconf(_SC_CLK_TCK);
    if (hz > 0 && start_ticks) proc_start_mono = (double)start_ticks / (double)hz;
}

static double rel_ms(void) {
    if (proc_start_mono < 0.0) return -1.0;
    return (mono_now() - proc_start_mono) * 1000.0;
}

static void trace_event(const char *name, const char *phase, double start_ms, double end_ms) {
    pthread_mutex_lock(&trace_mu);
    if (start_ms >= 0.0)
        fprintf(stderr, "STAGE %.3f %.3f %.3f %s %s\n", start_ms, end_ms, end_ms - start_ms, name, phase);
    else
        fprintf(stderr, "STAGE %.3f %s %s\n", end_ms, name, phase);
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
}

#define TRACE_WRAP0(ret, name) \
    typedef ret (*name##_fn)(void); \
    ret name(void) { \
        static name##_fn real_fn = NULL; \
        if (!real_fn) real_fn = (name##_fn)dlsym(RTLD_NEXT, #name); \
        double a = rel_ms(); ret r = real_fn(); double b = rel_ms(); \
        trace_event(#name, "exit", a, b); return r; \
    }

xcb_connection_t *xcb_connect(const char *display, int *screenp) {
    typedef xcb_connection_t *(*fn)(const char *, int *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "xcb_connect");
    double a = rel_ms(); xcb_connection_t *r = real_fn(display, screenp); double b = rel_ms();
    trace_event("xcb_connect", "exit", a, b); return r;
}

xcb_void_cookie_t xcb_map_window(xcb_connection_t *c, xcb_window_t window) {
    typedef xcb_void_cookie_t (*fn)(xcb_connection_t *, xcb_window_t);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "xcb_map_window");
    double a = rel_ms(); xcb_void_cookie_t r = real_fn(c, window); double b = rel_ms();
    trace_event("xcb_map_window", "exit", a, b); return r;
}

struct xkb_context *xkb_context_new(enum xkb_context_flags flags) {
    typedef struct xkb_context *(*fn)(enum xkb_context_flags);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "xkb_context_new");
    double a = rel_ms(); struct xkb_context *r = real_fn(flags); double b = rel_ms();
    trace_event("xkb_context_new", "exit", a, b); return r;
}

struct xkb_keymap *xkb_keymap_new_from_names(struct xkb_context *context, const struct xkb_rule_names *names, enum xkb_keymap_compile_flags flags) {
    typedef struct xkb_keymap *(*fn)(struct xkb_context *, const struct xkb_rule_names *, enum xkb_keymap_compile_flags);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "xkb_keymap_new_from_names");
    double a = rel_ms(); struct xkb_keymap *r = real_fn(context, names, flags); double b = rel_ms();
    trace_event("xkb_keymap_new_from_names", "exit", a, b); return r;
}

WGPUInstance wgpuCreateInstance(WGPUInstanceDescriptor const *descriptor) {
    typedef WGPUInstance (*fn)(WGPUInstanceDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuCreateInstance");
    double a = rel_ms(); WGPUInstance r = real_fn(descriptor); double b = rel_ms();
    trace_event("wgpuCreateInstance", "exit", a, b); return r;
}

WGPUSurface wgpuInstanceCreateSurface(WGPUInstance instance, WGPUSurfaceDescriptor const *descriptor) {
    typedef WGPUSurface (*fn)(WGPUInstance, WGPUSurfaceDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuInstanceCreateSurface");
    double a = rel_ms(); WGPUSurface r = real_fn(instance, descriptor); double b = rel_ms();
    trace_event("wgpuInstanceCreateSurface", "exit", a, b); return r;
}

size_t wgpuInstanceEnumerateAdapters(WGPUInstance instance, WGPU_NULLABLE WGPUInstanceEnumerateAdapterOptions const *options, WGPU_NULLABLE WGPUAdapter *adapters) {
    typedef size_t (*fn)(WGPUInstance, WGPUInstanceEnumerateAdapterOptions const *, WGPUAdapter *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuInstanceEnumerateAdapters");
    double a = rel_ms(); size_t r = real_fn(instance, options, adapters); double b = rel_ms();
    trace_event("wgpuInstanceEnumerateAdapters", "exit", a, b); return r;
}

WGPUFuture wgpuInstanceRequestAdapter(WGPUInstance instance, WGPURequestAdapterOptions const *options, WGPURequestAdapterCallbackInfo callbackInfo) {
    typedef WGPUFuture (*fn)(WGPUInstance, WGPURequestAdapterOptions const *, WGPURequestAdapterCallbackInfo);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuInstanceRequestAdapter");
    double a = rel_ms(); WGPUFuture r = real_fn(instance, options, callbackInfo); double b = rel_ms();
    trace_event("wgpuInstanceRequestAdapter", "call-exit", a, b); return r;
}

WGPUFuture wgpuAdapterRequestDevice(WGPUAdapter adapter, WGPUDeviceDescriptor const *descriptor, WGPURequestDeviceCallbackInfo callbackInfo) {
    typedef WGPUFuture (*fn)(WGPUAdapter, WGPUDeviceDescriptor const *, WGPURequestDeviceCallbackInfo);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuAdapterRequestDevice");
    double a = rel_ms(); WGPUFuture r = real_fn(adapter, descriptor, callbackInfo); double b = rel_ms();
    trace_event("wgpuAdapterRequestDevice", "call-exit", a, b); return r;
}

WGPUShaderModule wgpuDeviceCreateShaderModule(WGPUDevice device, WGPUShaderModuleDescriptor const *descriptor) {
    typedef WGPUShaderModule (*fn)(WGPUDevice, WGPUShaderModuleDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDeviceCreateShaderModule");
    double a = rel_ms(); WGPUShaderModule r = real_fn(device, descriptor); double b = rel_ms();
    trace_event("wgpuDeviceCreateShaderModule", "exit", a, b); return r;
}

WGPURenderPipeline wgpuDeviceCreateRenderPipeline(WGPUDevice device, WGPURenderPipelineDescriptor const *descriptor) {
    typedef WGPURenderPipeline (*fn)(WGPUDevice, WGPURenderPipelineDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDeviceCreateRenderPipeline");
    double a = rel_ms(); WGPURenderPipeline r = real_fn(device, descriptor); double b = rel_ms();
    trace_event("wgpuDeviceCreateRenderPipeline", "exit", a, b); return r;
}

WGPUPipelineLayout wgpuDeviceCreatePipelineLayout(WGPUDevice device, WGPUPipelineLayoutDescriptor const *descriptor) {
    typedef WGPUPipelineLayout (*fn)(WGPUDevice, WGPUPipelineLayoutDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDeviceCreatePipelineLayout");
    double a = rel_ms(); WGPUPipelineLayout r = real_fn(device, descriptor); double b = rel_ms();
    trace_event("wgpuDeviceCreatePipelineLayout", "exit", a, b); return r;
}

WGPUBindGroupLayout wgpuDeviceCreateBindGroupLayout(WGPUDevice device, WGPUBindGroupLayoutDescriptor const *descriptor) {
    typedef WGPUBindGroupLayout (*fn)(WGPUDevice, WGPUBindGroupLayoutDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDeviceCreateBindGroupLayout");
    double a = rel_ms(); WGPUBindGroupLayout r = real_fn(device, descriptor); double b = rel_ms();
    trace_event("wgpuDeviceCreateBindGroupLayout", "exit", a, b); return r;
}

WGPUBuffer wgpuDeviceCreateBuffer(WGPUDevice device, WGPUBufferDescriptor const *descriptor) {
    typedef WGPUBuffer (*fn)(WGPUDevice, WGPUBufferDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDeviceCreateBuffer");
    double a = rel_ms(); WGPUBuffer r = real_fn(device, descriptor); double b = rel_ms();
    trace_event("wgpuDeviceCreateBuffer", "exit", a, b); return r;
}

WGPUTexture wgpuDeviceCreateTexture(WGPUDevice device, WGPUTextureDescriptor const *descriptor) {
    typedef WGPUTexture (*fn)(WGPUDevice, WGPUTextureDescriptor const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDeviceCreateTexture");
    double a = rel_ms(); WGPUTexture r = real_fn(device, descriptor); double b = rel_ms();
    trace_event("wgpuDeviceCreateTexture", "exit", a, b); return r;
}

WGPUStatus wgpuSurfacePresent(WGPUSurface surface) {
    typedef WGPUStatus (*fn)(WGPUSurface);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuSurfacePresent");
    double a = rel_ms(); WGPUStatus r = real_fn(surface); double b = rel_ms();
    trace_event("wgpuSurfacePresent", "exit", a, b); return r;
}

TRACE_WRAP0(FcBool, FcInit)

FcPattern *FcFontMatch(FcConfig *config, FcPattern *p, FcResult *result) {
    typedef FcPattern *(*fn)(FcConfig *, FcPattern *, FcResult *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "FcFontMatch");
    double a = rel_ms(); FcPattern *r = real_fn(config, p, result); double b = rel_ms();
    trace_event("FcFontMatch", "exit", a, b); return r;
}

FT_Error FT_Init_FreeType(FT_Library *alibrary) {
    typedef FT_Error (*fn)(FT_Library *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "FT_Init_FreeType");
    double a = rel_ms(); FT_Error r = real_fn(alibrary); double b = rel_ms();
    trace_event("FT_Init_FreeType", "exit", a, b); return r;
}

FT_Error FT_New_Face(FT_Library library, const char *filepathname, FT_Long face_index, FT_Face *aface) {
    typedef FT_Error (*fn)(FT_Library, const char *, FT_Long, FT_Face *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "FT_New_Face");
    double a = rel_ms(); FT_Error r = real_fn(library, filepathname, face_index, aface); double b = rel_ms();
    pthread_mutex_lock(&trace_mu);
    fprintf(stderr, "STAGE %.3f %.3f %.3f FT_New_Face %s\n", a, b, b - a, filepathname ? filepathname : "?");
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
    return r;
}

hb_buffer_t *hb_buffer_create(void) {
    typedef hb_buffer_t *(*fn)(void);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "hb_buffer_create");
    double a = rel_ms(); hb_buffer_t *r = real_fn(); double b = rel_ms();
    trace_event("hb_buffer_create", "exit", a, b); return r;
}

void hb_shape(hb_font_t *font, hb_buffer_t *buffer, const hb_feature_t *features, unsigned int num_features) {
    typedef void (*fn)(hb_font_t *, hb_buffer_t *, const hb_feature_t *, unsigned int);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "hb_shape");
    double a = rel_ms(); real_fn(font, buffer, features, num_features); double b = rel_ms();
    pthread_mutex_lock(&trace_mu);
    hb_shape_count++;
    hb_shape_ms += b - a;
    fprintf(stderr, "STAGE %.3f hb_shape_agg count=%llu total_ms=%.3f\n", b, (unsigned long long)hb_shape_count, hb_shape_ms);
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
}

FT_Error FT_Load_Glyph(FT_Face face, FT_UInt glyph_index, FT_Int32 load_flags) {
    typedef FT_Error (*fn)(FT_Face, FT_UInt, FT_Int32);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "FT_Load_Glyph");
    double a = rel_ms(); FT_Error r = real_fn(face, glyph_index, load_flags); double b = rel_ms();
    pthread_mutex_lock(&trace_mu);
    ft_load_count++;
    ft_load_ms += b - a;
    pthread_mutex_unlock(&trace_mu);
    return r;
}


void wgpuSurfaceConfigure(WGPUSurface surface, WGPUSurfaceConfiguration const *config) {
    typedef void (*fn)(WGPUSurface, WGPUSurfaceConfiguration const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuSurfaceConfigure");
    double a = rel_ms(); real_fn(surface, config); double b = rel_ms();
    trace_event("wgpuSurfaceConfigure", "exit", a, b);
}

WGPUStatus wgpuSurfaceGetCapabilities(WGPUSurface surface, WGPUAdapter adapter, WGPUSurfaceCapabilities *capabilities) {
    typedef WGPUStatus (*fn)(WGPUSurface, WGPUAdapter, WGPUSurfaceCapabilities *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuSurfaceGetCapabilities");
    double a = rel_ms(); WGPUStatus r = real_fn(surface, adapter, capabilities); double b = rel_ms();
    trace_event("wgpuSurfaceGetCapabilities", "exit", a, b); return r;
}

void wgpuSurfaceGetCurrentTexture(WGPUSurface surface, WGPUSurfaceTexture *surfaceTexture) {
    typedef void (*fn)(WGPUSurface, WGPUSurfaceTexture *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuSurfaceGetCurrentTexture");
    double a = rel_ms(); real_fn(surface, surfaceTexture); double b = rel_ms();
    trace_event("wgpuSurfaceGetCurrentTexture", "exit", a, b);
}

void wgpuQueueSubmit(WGPUQueue queue, size_t commandCount, WGPUCommandBuffer const *commands) {
    typedef void (*fn)(WGPUQueue, size_t, WGPUCommandBuffer const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuQueueSubmit");
    double a = rel_ms(); real_fn(queue, commandCount, commands); double b = rel_ms();
    trace_event("wgpuQueueSubmit", "exit", a, b);
}

void wgpuQueueWriteBuffer(WGPUQueue queue, WGPUBuffer buffer, uint64_t bufferOffset, void const *data, size_t size) {
    typedef void (*fn)(WGPUQueue, WGPUBuffer, uint64_t, void const *, size_t);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuQueueWriteBuffer");
    double a = rel_ms(); real_fn(queue, buffer, bufferOffset, data, size); double b = rel_ms();
    pthread_mutex_lock(&trace_mu);
    fprintf(stderr, "STAGE %.3f %.3f %.3f wgpuQueueWriteBuffer bytes=%zu\n", a, b, b-a, size);
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
}

void wgpuQueueWriteTexture(WGPUQueue queue, WGPUTexelCopyTextureInfo const *destination, void const *data, size_t dataSize, WGPUTexelCopyBufferLayout const *dataLayout, WGPUExtent3D const *writeSize) {
    typedef void (*fn)(WGPUQueue, WGPUTexelCopyTextureInfo const *, void const *, size_t, WGPUTexelCopyBufferLayout const *, WGPUExtent3D const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuQueueWriteTexture");
    double a = rel_ms(); real_fn(queue, destination, data, dataSize, dataLayout, writeSize); double b = rel_ms();
    pthread_mutex_lock(&trace_mu);
    fprintf(stderr, "STAGE %.3f %.3f %.3f wgpuQueueWriteTexture bytes=%zu\n", a, b, b-a, dataSize);
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
}

WGPUBool wgpuDevicePoll(WGPUDevice device, WGPUBool wait, WGPUSubmissionIndex const *submissionIndex) {
    typedef WGPUBool (*fn)(WGPUDevice, WGPUBool, WGPUSubmissionIndex const *);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "wgpuDevicePoll");
    double a = rel_ms(); WGPUBool r = real_fn(device, wait, submissionIndex); double b = rel_ms();
    trace_event(wait ? "wgpuDevicePollWait" : "wgpuDevicePoll", "exit", a, b); return r;
}

FT_Error FT_Render_Glyph(FT_GlyphSlot slot, FT_Render_Mode render_mode) {
    typedef FT_Error (*fn)(FT_GlyphSlot, FT_Render_Mode);
    static fn real_fn = NULL;
    if (!real_fn) real_fn = (fn)dlsym(RTLD_NEXT, "FT_Render_Glyph");
    double a = rel_ms(); FT_Error r = real_fn(slot, render_mode); double b = rel_ms();
    pthread_mutex_lock(&trace_mu);
    ft_load_count++;
    ft_load_ms += b - a;
    fprintf(stderr, "STAGE %.3f ft_render_agg count=%llu total_ms=%.3f\n", b, (unsigned long long)ft_load_count, ft_load_ms);
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
    return r;
}

__attribute__((destructor)) static void trace_done(void) {
    pthread_mutex_lock(&trace_mu);
    fprintf(stderr, "STAGE %.3f process_exit hb_shape_count=%llu hb_shape_ms=%.3f ft_load_count=%llu ft_load_ms=%.3f\n",
            rel_ms(), (unsigned long long)hb_shape_count, hb_shape_ms,
            (unsigned long long)ft_load_count, ft_load_ms);
    fflush(stderr);
    pthread_mutex_unlock(&trace_mu);
}
