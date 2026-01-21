"""
IDA Pro plugin: ida-to-wstr
Convert string variables to wchar_t arrays in pseudocode view

Author: Milankovo
License: MIT
"""

import logging
import idaapi

logger = logging.getLogger("ida-to-wstr")
logger.setLevel(logging.INFO)


class ToWstrActionHandler(idaapi.action_handler_t):
    def __init__(self):
        idaapi.action_handler_t.__init__(self)

    def activate(self, ctx):
        vu: idaapi.vdui_t = idaapi.get_widget_vdui(ctx.widget)
        vu.get_current_item(idaapi.USE_KEYBOARD)

        lvar = vu.item.get_lvar()
        if not lvar:
            logger.debug("No local variable found at cursor")
            return 0

        t: idaapi.tinfo_t = lvar.type()
        logger.info(f"Converting variable type: {t.dstr()}")

        sz = t.get_size()
        new_type = idaapi.tinfo_t()
        decl = f"wchar_t x[{sz // 2}];"
        
        if not new_type.parse(decl):
            logger.error(f"Failed to parse type declaration: {decl}")
            # t = idaapi.tinfo_t("typedef unsigned __int16 wchar_t;")
            # t.save_type()
            return 0
        
        vu.set_lvar_type(lvar, new_type)
        vu.refresh_ctext(False)
        logger.info(f"Successfully converted to: {new_type.dstr()}")
        return 1

    def update(self, ctx):
        return (
            idaapi.AST_ENABLE_FOR_WIDGET
            if ctx.widget_type == idaapi.BWN_PSEUDOCODE
            else idaapi.AST_DISABLE_FOR_WIDGET
        )


class IdaToWstrPlugin(idaapi.plugin_t):
    flags = idaapi.PLUGIN_HIDE
    comment = "Convert string variables to wchar_t arrays in pseudocode view"
    help = "In the pseudocode view, select a string variable and use the 'Make wstr_t' action to convert it to a wchar_t array"
    wanted_name = "ida-to-wstr"
    actname = "hx:ida_to_wstr"
    wanted_hotkey = ""

    def init(self):
        addon = idaapi.addon_info_t()
        addon.id = "milankovo.ida-to-wstr"
        addon.name = "ida-to-wstr"
        addon.producer = "Milankovo"
        addon.url = "https://github.com/milankovo/ida-to-wstr"
        addon.version = "1.0.1"
        idaapi.register_addon(addon)
        
        if not idaapi.init_hexrays_plugin():
            logger.warning("Hexrays plugin not available, skipping initialization")
            return idaapi.PLUGIN_SKIP
        
        action = idaapi.action_desc_t(
            self.actname, "Make wstr_t", ToWstrActionHandler(), "s"
        )
        idaapi.register_action(action)
        logger.info("ida-to-wstr plugin initialized successfully")
        return idaapi.PLUGIN_KEEP

    def term(self):
        try:
            idaapi.unregister_action(self.actname)
            logger.info("ida-to-wstr plugin terminated")
        except Exception as e:
            logger.error(f"Error during plugin termination: {e}")

    def run(self, arg):
        pass


def PLUGIN_ENTRY():
    return IdaToWstrPlugin()
