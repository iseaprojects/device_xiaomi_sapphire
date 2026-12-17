LOCAL_PATH := $(call my-dir)
include $(CLEAR_VARS)
    LOCAL_MODULE := miui_prebuilt
    LOCAL_MODULE_TAGS := optional
    LOCAL_MODULE_CLASS := ETC
    LOCAL_MODULE_PATH := $(TARGET_RECOVERY_ROOT_OUT)
    LOCAL_HOST_REQUIRED_MODULES := depmod
    LOCAL_POST_INSTALL_CMD += \
        mkdir -p $(TARGET_RECOVERY_ROOT_OUT)/vendor; \
        cp -rf $(LOCAL_PATH)/vendor $(TARGET_RECOVERY_ROOT_OUT)/; \
        mkdir -p $(TARGET_RECOVERY_ROOT_OUT)/vendor_boot; \
        cp -rf $(LOCAL_PATH)/vendor_boot $(TARGET_RECOVERY_ROOT_OUT); \
        echo "Calling depmod on miui_prebuilt"; \
        $(DEPMOD) -b $(TARGET_RECOVERY_ROOT_OUT)/vendor 1.1; \
        rm -rf $(TARGET_RECOVERY_ROOT_OUT)/lib/modules/6.18; \
        mkdir -p $(TARGET_RECOVERY_ROOT_OUT)/lib/modules/6.18; \
        cp -f $(LOCAL_PATH)/vendor/lib/modules/1.1/modules.load.recovery $(TARGET_RECOVERY_ROOT_OUT)/lib/modules/6.18/modules.load.recovery; \
        cp -f $(addprefix $(LOCAL_PATH)/vendor/lib/modules/1.1/,$(shell cat $(LOCAL_PATH)/vendor/lib/modules/1.1/modules.load.recovery)) $(TARGET_RECOVERY_ROOT_OUT)/lib/modules/6.18/; \
        echo "Calling depmod on recovery lib/modules/6.18"; \
        $(DEPMOD) -b $(TARGET_RECOVERY_ROOT_OUT) 6.18;
include $(BUILD_PHONY_PACKAGE)
