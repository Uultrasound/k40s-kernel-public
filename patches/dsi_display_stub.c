/*
 * Stub implementations for dsi_display_* symbols referenced by
 * drivers/gpu/drm/drm_sysfs.c in Xiaomi's munch QSSI kernel.
 *
 * The real implementations live in techpack/display/msm, which Xiaomi
 * did not publish in the OSS tree (only techpack/stub exists). Without
 * them, vmlinux linking fails with undefined references. These stubs
 * keep the kernel linkable; MIUI's private display-debug sysfs entries
 * become non-functional but boot and display are unaffected.
 */
#include <linux/types.h>
#include <linux/kernel.h>
#include <linux/device.h>
#include <drm/drm_connector.h>

int dsi_display_set_disp_param(struct drm_connector *connector, u32 param) { return 0; }
int dsi_display_get_disp_param(struct drm_connector *connector, u32 *param) { return 0; }
int dsi_display_write_mipi_reg(struct drm_connector *connector, char *buf) { return 0; }
ssize_t dsi_display_read_mipi_reg(struct drm_connector *connector, char *buf) { return 0; }
ssize_t dsi_display_read_oled_pmic_id(struct drm_connector *connector, char *buf) { return 0; }
ssize_t dsi_display_read_panel_info(struct drm_connector *connector, char *buf) { return 0; }
ssize_t dsi_display_read_wp_info(struct drm_connector *connector, char *buf) { return 0; }
ssize_t dsi_display_read_dynamic_fps(struct drm_connector *connector, char *buf) { return 0; }
int dsi_display_set_doze_brightness(struct drm_connector *connector, u32 doze_brightness) { return 0; }
ssize_t dsi_display_get_doze_brightness(struct drm_connector *connector, char *buf) { return 0; }
int dsi_display_read_gamma_param(struct drm_connector *connector) { return 0; }
int dsi_display_print_gamma_param(struct drm_connector *connector, char *buf) { return 0; }
ssize_t smart_fps_value_show(struct device *device, struct device_attribute *attr, char *buf) { return 0; }
ssize_t dsi_display_fod_get(struct drm_connector *connector, char *buf) { return 0; }
ssize_t complete_commit_time_get(struct drm_connector *connector, char *buf) { return 0; }
int dsi_display_set_thermal_hbm_disabled(struct drm_connector *connector, bool disabled) { return 0; }
int dsi_display_get_thermal_hbm_disabled(struct drm_connector *connector, bool *disabled) { return 0; }
ssize_t dsi_display_get_hw_vsync_info(struct drm_connector *connector, char *buf) { return 0; }
