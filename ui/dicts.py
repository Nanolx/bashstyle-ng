# coding=utf-8
# ##################################################### #
#                                                       #
# This is BashStyle-NG                                  #
#                                                       #
# Licensed under GNU GENERAL PUBLIC LICENSE v3          #
#                                                       #
# Copyright Christopher Roy Bratušek                        #
#                                                       #
# ##################################################### #

color_styles = {
    0: "normal",
    1: "bright",
    2: "dimmed",
    3: "inverted",
    4: "underlined",
}

less_foreground_colors = {
    0: "$lfblack",
    1: "$lfred",
    2: "$lfgreen",
    3: "$lfyellow",
    4: "$lfblue",
    5: "$lfmagenta",
    6: "$lfcyan",
    7: "$lfgrey",
    8: "$lfwhite",
    9: "$lfcoldblue",
    10: "$lfsmoothblue",
    11: "$lficeblue",
    12: "$lfturqoise",
    13: "$lfsmoothgreen",
    14: "$lfwinered",
    15: "$lfbrown",
    16: "$lfsilver",
    17: "$lfocher",
    18: "$lforange",
    19: "$lfpurple",
    20: "$lfpink",
    21: "$lfcream",
}

less_background_colors = {
   0: "$lbblack",
   1: "$lbred",
   2: "$lbgreen",
   3: "$lbyellow",
   4: "$lbblue",
   5: "$lbmagenta",
   6: "$lbcyan",
   7: "$lbgrey",
   8: "$lbwhite",
}

colors = {
    0: "$black",
    1: "$red",
    2: "$green",
    3: "$yellow",
    4: "$blue",
    5: "$magenta",
    6: "$cyan",
    7: "$grey",
    8: "$white",
    9: "$coldblue",
    10: "$smoothblue",
    11: "$iceblue",
    12: "$turqoise",
    13: "$smoothgreen",
    14: "$winered",
    15: "$brown",
    16: "$silver",
    17: "$ocher",
    18: "$orange",
    19: "$purple",
    20: "$pink",
    21: "$cream",
}

prompt_styles = {
    0: "separator",
    1: "vector",
    2: "clock",
    3: "equinox",
    4: "elite",
    5: "poweruser",
    6: "dirks",
    7: "dot_prompt",
    8: "sepa_ng",
    9: "quirk",
    10: "sputnik",
    11: "ayoli",
    12: "None",
}

history_types = {
    0: "erasedups",
    1: "ignoredups",
    2: "ignorespace",
    3: "ignoreboth",
}

bell_styles = {
    0: "audible",
    1: "visible",
    2: "none",
}

edit_modes = {
    0: "emacs",
    1: "vi",
 }

memory_types = {
    0: "free",
    1: "used",
    2: "both",
    3: "none",
   }

vim_foldmethods = {
   0: "indent",
   1: "marker",
   2: "manual",
   3: "expr",
   4: "syntax",
   5: "diff",
}

nano_fg_colors = {
    0: "white",
    1: "brightwhite",
    2: "black",
    3: "brightblack",
    4: "red",
    5: "brightred",
    6: "blue",
    7: "brightblue",
    8: "green",
    9: "brightgreen",
    10: "yellow",
    11: "brightyellow",
    12: "magenta",
    13: "brightmagenta",
    14: "cyan",
    15: "brightcyan",
}

nano_bg_colors = {
    0: "white",
    1: "black",
    2: "red",
    3: "blue",
    4: "green",
    5: "yellow",
    6: "magenta",
    7: "cyan",
}

ls_colors = {
    0: "$lblack",
    1: "$lred",
    2: "$lgreen",
    3: "$lyellow",
    4: "$lblue",
    5: "$lmagenta",
    6: "$lcyan",
    7: "$lgrey",
    8: "$lwhite",
    9: "$lcoldblue",
    10: "$lsmoothblue",
    11: "$liceblue",
    12: "$lturqoise",
    13: "$lsmoothgreen",
    14: "$lwinered",
    15: "$lbrown",
    16: "$lsilver",
    17: "$locher",
    18: "$lorange",
    19: "$lpurple",
    20: "$lpink",
    21: "$lcream",
}

# GCC Colors

gcc_colors = {
    0: "01;37",
    1: "01;30",
    2: "01;31",
    3: "01;34",
    4: "01;32",
    5: "01;33",
    6: "01;35",
    7: "01;36",
    8: "01",
}

# Grep Colors

grep_colors = {
    0: "37",
    1: "30",
    2: "31",
    3: "34",
    4: "32",
    5: "33",
    6: "35",
    7: "36",
    8: "",
}

# globsort

globsort_modes = {
    0: "name",
    1: "-name",
    2: "numeric",
    3: "-numeric",
    4: "size",
    5: "-size",
    6: "mtime",
    7: "-mtime",
    8: "ctime",
    9: "-ctime",
    10: "atime",
    11: "-atime",
    12: "blocks",
    13: "-blocks",
}

# Keybindings

keybindings = {
    "undo",
    "upcase_word",
    "capitalize_word",
    "downcase_word",
    "transpose_words",
    "transpose_chars",
    "unix_word_rubout",
    "kill_word",
    "possible_filename_completions",
    "possible_hostname_completions",
    "possible_username_completions",
    "possible_variable_completions",
    "kill_line",
    "unix_line_discard",
    "beginning_of_line",
    "end_of_line",
    "clear_screen",
    "history_search_forward",
    "history_search_backward",
    "complete_path",
    "alias_expand_line",
    "backward_char",
    "backward_delete_char",
    "delete_char",
    "forward_char",
    "backward_word",
    "forward_word",
    "overwrite_mode",
    "menu_complete",
    "menu_complete_backward",
    "rerun_root",
    "backward_kill_line",
    "list_keys",
    "next_screen_line",
    "previous_screen_line",
    "spell_correct_word",
    "fetch_history",
    "rl_clear_display",
    "plocate",
    "plocate_file",
}

# IconView Stuff

iconview_icons = ["bashstyle-ng-style", "bashstyle-ng-alias",
                  "bashstyle-ng-advanced", "bashstyle-ng-shopts",
                  "bashstyle-ng-git", "bashstyle-ng-readline",
                  "bashstyle-ng-vim", "bashstyle-ng-nano",
                  "bashstyle-ng-ls", "bashstyle-ng-man",
                  "bashstyle-ng-gcc", "bashstyle-ng-keys",
                  "bashstyle-ng-custom", "bashstyle-ng-config",
                  "bashstyle-ng-doc", "bashstyle-ng-info",]

iconview_labels = {
    "bashstyle-ng-style": _("General Style"),
    "bashstyle-ng-alias": _("Aliases"),
    "bashstyle-ng-advanced": _("Advanced"),
    "bashstyle-ng-readline": _("Readline"),
    "bashstyle-ng-vim": _("Vi improved"),
    "bashstyle-ng-nano": _("GNU Nano"),
    "bashstyle-ng-ls": _("LS colors"),
    "bashstyle-ng-custom": _("Custom Prompt"),
    "bashstyle-ng-shopts": _("Shell Options"),
    "bashstyle-ng-git": _("Git"),
    "bashstyle-ng-info": _("About"),
    "bashstyle-ng-keys": _("Keybindings"),
    "bashstyle-ng-config": _("Configuration"),
    "bashstyle-ng-doc": _("Documentation"),
    "bashstyle-ng-man": _("Manpage Colors"),
    "bashstyle-ng-gcc": _("GCC & Grep Colors"),
}

notebook_pages = {
    _("General Style"): 1,
    _("Aliases"): 2,
    _("Advanced"): 3,
    _("Readline"): 4,
    _("Vi improved"): 5,
    _("GNU Nano"): 6,
    _("LS colors"): 7,
    _("Manpage Colors"): 15,
    _("Custom Prompt"): 8,
    _("Shell Options"): 10,
    _("Git"): 9,
    _("About"): 12,
    _("Keybindings"): 11,
    _("BashStyle-NG StartUp"): 13,
    _("Configuration"): 14,
    _("GCC & Grep Colors"): 16,
    _("Documentation"): 0,
}

notebook_pages_doc = {
    1: "Style-Options.html",
    2: "Aliases.html",
    3: "Advanced-Options.html",
    4: "Readline-Options.html",
    5: "Vim-Options.html",
    6: "Nano-Options.html",
    7: "LS-Colors.html",
    15: "Manpage-Colors.html",
    8: "Custom-Prompt-Builder.html",
    10: "Shell-Options.html",
    9: "Git-Options.html",
    12: "Introduction.html",
    11: "Key-Bindings.html",
    13: "First-Start.html",
    14: "Configuration-Files.html",
    16: "GCC-_0026-Grep-Colors.html",
}

# Custom Prompt Builder

counters_p_c = {
    1: "\\$(promptkit countoverallfiles)",
    2: "\\$(promptkit countvisiblefiles)",
}

counters_ps1 = {
    1: "\\$(promptkit countoverallfiles)",
    2: "\\$(promptkit countvisiblefiles)",
}

load_getters_p_c = {
    1: "$(promptkit load1)",
    2: "$(promptkit load5)",
    3: "$(promptkit load15)",
}

load_getters_ps1 = {
    1: "\\$(promptkit load1)",
    2: "\\$(promptkit load5)",
    3: "\\$(promptkit load15)",
}

memory_getters_p_c = {
    1: "$(promptkit usedram)",
    2: "$(promptkit freeram)",
    3: "$(promptkit usedram%)",
    4: "$(promptkit freeram%)",
}

memory_getters_ps1 = {
    1: "\\$(promptkit usedram)",
    2: "\\$(promptkit freeram)",
    3: "\\$(promptkit usedram%)",
    4: "\\$(promptkit freeram%)",
 }

space_getters_p_c = {
    1: "$(promptkit usedspace <device>)",
    2: "$(promptkit freespace <device>)",
    3: "$(promptkit usedspace% <device>)",
    4: "$(promptkit freespace% <device>)",
 }

space_getters_ps1 = {
    1: "\\$(promptkit usedspace <device>)",
    2: "\\$(promptkit freespace <device>)",
    3: "\\$(promptkit usedspace% <device>)",
    4: "\\$(promptkit freespace% <device>)",
}

promptkit_getters_p_c = {
    1: "\\$(promptkit branch)",
    2: "\\$(promptkit revision)",
    3: "\\$(promptkit action)",
    4: "\\$(promptkit branch):\\$(promptkit revision):\\$(promptkit action)",
}

promptkit_getters_ps1 = {
    1: "$(promptkit branch)",
    2: "$(promptkit revision)",
    3: "$(promptkit action)",
    4: "$(promptkit branch):$(promptkit revision):$(promptkit action)",
}

symbolic_colors_p_c = {
    1: "${ecolor_user}",
    2: "${ecolor_host}",
    3: "${ecolor_date}",
    4: "${ecolor_time}",
    5: "${ecolor_wdir}",
    6: "${ecolor_font}",
    7: "${ecolor_separator}",
    8: "${ecolor_uptime}",
    9: "${ecolor_ps}",
}

symbolic_colors_ps1 = {
    1: "${color_user}",
    2: "${color_host}",
    3: "${color_date}",
    4: "${color_time}",
    5: "${color_wdir}",
    6: "${color_font}",
    7: "${color_separator}",
    8: "${color_uptime}",
    9: "${color_ps}",
}

bat_themes = {
    0: "1337",
    1: "Catppuccin Frappe",
    2: "Catppuccin Latte",
    3: "Catppuccin Macchiato",
    4: "Catppuccin Mocha",
    5: "Coldark-Cold",
    6: "Coldark-Dark",
    7: "DarkNeon",
    8: "Dracula",
    9: "GitHub",
    10: "Monokai Extended",
    11: "Monokai Extended Bright",
    12: "Monokai Extended Light",
    13: "Monokai Extended Origin",
    14: "Nord",
    15: "OneHalfDark",
    16: "OneHalfLight",
    17: "Solarized (dark)",
    18: "Solarized (light)",
    19: "Sublime Snazzy",
    20: "TwoDark",
    21: "Visual Studio Dark+",
    22: "ansi",
    23: "base16",
    24: "base16-256",
    25: "gruvbox-dark",
    26: "gruvbox-light",
    27: "zenburn",
}

vivid_colorschemes = {
    0: "alabaster_dark",
    1: "ayu",
    2: "catppuccin-frappe",
    3: "catppuccin-latte",
    4: "catppuccin-macchiato",
    5: "catppuccin-mocha",
    6: "dracula",
    7: "gruvbox-dark",
    8: "gruvbox-dark-hard",
    9: "gruvbox-dark-soft",
    10: "gruvbox-light",
    11: "gruvbox-light-hard",
    12: "gruvbox-light-soft",
    13: "iceberg-dark",
    14: "jellybeans",
    15: "lava",
    16: "modus-operandi",
    17: "molokai",
    18: "nord",
    19: "one-dark",
    20: "one-light",
    21: "snazzy",
    22: "solarized-dark",
    23: "solarized-light",
}
