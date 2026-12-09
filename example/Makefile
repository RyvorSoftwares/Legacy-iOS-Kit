ARCHS = armv7
TARGET = iphone:clang:9.3:9.0
THEOS_PACKAGE_SCHEME =
include $(THEOS)/makefiles/common.mk
APPLICATION_NAME = LIKDemo
LIK_ROOT = ..
LIK_MODULES = Core Network Secrets UI Discovery
include ../kit.mk
LIKDemo_FILES = main.m $(LIK_FILES)
LIKDemo_FRAMEWORKS = UIKit $(LIK_FRAMEWORKS)
LIKDemo_CFLAGS = $(LIK_CFLAGS) -marm -fno-optimize-sibling-calls
LIKDemo_LDFLAGS = -lc++
LIKDemo_INSTALL_PATH = /Applications
include $(THEOS_MAKE_PATH)/application.mk
