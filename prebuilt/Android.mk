LOCAL_PATH := $(call my-dir)
include $(CLEAR_VARS)
    LOCAL_MODULE := miui_prebuilt
    LOCAL_MODULE_TAGS := optional
    LOCAL_MODULE_CLASS := ETC
    LOCAL_MODULE_PATH := $(TARGET_RECOVERY_ROOT_OUT)
    # Recovery ships no kernel-specific .ko binaries. First-stage modules are
    # provided by the installed vendor_boot at runtime; TWRP loads the rest
    # from vendor_dlkm (see TW_LOAD_VENDOR_MODULES in device.mk). Only device
    # firmware and userspace prebuilts are copied into the ramdisk.
    # For 6.18 kernels, stage1-manifest-6.18/ provides metadata-only
    # absolute-path modules.dep + a fixed modules.load.recovery so init loads
    # the installed /lib/modules/*.ko files (see tools/gen_stage1_manifest.py).
    # Stock 5.15 kernels ignore the 6.18 directory and use vendor_boot's list.
    LOCAL_POST_INSTALL_CMD += \
        rm -rf $(TARGET_RECOVERY_ROOT_OUT)/lib/modules \
               $(TARGET_RECOVERY_ROOT_OUT)/vendor/lib/modules \
               $(TARGET_RECOVERY_ROOT_OUT)/vendor_boot; \
        mkdir -p $(TARGET_RECOVERY_ROOT_OUT)/lib/modules/6.18 \
                   $(TARGET_RECOVERY_ROOT_OUT)/vendor; \
        cp -rf $(LOCAL_PATH)/stage1-manifest-6.18/. \
               $(TARGET_RECOVERY_ROOT_OUT)/lib/modules/6.18/; \
        cp -rf $(LOCAL_PATH)/vendor $(TARGET_RECOVERY_ROOT_OUT)/; \
        if [ -d $(TARGET_RECOVERY_ROOT_OUT)/twres ]; then \
            cp -f $(LOCAL_PATH)/credits.txt $(TARGET_RECOVERY_ROOT_OUT)/twres/credits.txt; \
        fi
include $(BUILD_PHONY_PACKAGE)
