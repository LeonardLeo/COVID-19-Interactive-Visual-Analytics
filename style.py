# -*- coding: utf-8 -*-
"""
Created on Thu Jun 13 22:12:16 2024

@author: lEO
"""

colors = {
    'color': '#000000',
    'background_color': '#FFFFFF',
    'border_color': '#000000',
    'outline_color': '#000000'
}

fonts = {
    'font_family': 'Arial, sans-serif',
    'font_size': '14px',
    'font_weight': 'normal',
    'line_height': '1.5',
    'letter_spacing': 'normal',
    'text_align': 'left',
    'text_decoration': 'none',
    'text_transform': 'none',
    'text_shadow': '1px 1px 2px #000000'
}

spacing = {
    'margin': '10px',
    'margin_top': '10px',
    'margin_right': '10px',
    'margin_bottom': '10px',
    'margin_left': '10px',
    'padding': '10px',
    'padding_top': '10px',
    'padding_right': '10px',
    'padding_bottom': '10px',
    'padding_left': '10px'
}

borders = {
    'border': '1px solid #000000',
    'border_top': '1px solid #000000',
    'border_right': '1px solid #000000',
    'border_bottom': '1px solid #000000',
    'border_left': '1px solid #000000',
    'border_radius': '5px',
    'outline': 'none'
}

layout = {
    'display': 'block',
    'position': 'relative',
    'top': '0px',
    'right': '0px',
    'bottom': '0px',
    'left': '0px',
    'float': 'none',
    'clear': 'both',
    'overflow': 'visible',
    'z_index': '1'
}

sizes = {
    'width': '100%',
    'height': 'auto',
    'max_width': '100%',
    'max_height': '100%',
    'min_width': '0',
    'min_height': '0'
}

text_styles = {
    'white_space': 'normal',
    'word_wrap': 'break-word',
    'text_overflow': 'ellipsis'
}

box_shadow = {
    'box_shadow': '0 4px 8px 0 rgba(0, 0, 0, 0.2), 0 6px 20px 0 rgba(0, 0, 0, 0.19)'
}

flexbox = {
    'display': 'flex',
    'flex_direction': 'row',
    'flex_wrap': 'nowrap',
    'justify_content': 'flex-start',
    'align_items': 'stretch',
    'align_content': 'stretch',
    'flex_grow': '0',
    'flex_shrink': '1',
    'flex_basis': 'auto',
    'order': '0'
}

grid = {
    'display': 'grid',
    'grid_template_columns': 'repeat(3, 1fr)',
    'grid_template_rows': 'auto',
    'grid_column_gap': '10px',
    'grid_row_gap': '10px',
    'grid_auto_flow': 'row'
}

animation = {
    'animation_name': 'none',
    'animation_duration': '0s',
    'animation_timing_function': 'ease',
    'animation_delay': '0s',
    'animation_iteration_count': '1',
    'animation_direction': 'normal',
    'animation_fill_mode': 'none',
    'animation_play_state': 'running'
}

transitions = {
    'transition_property': 'all',
    'transition_duration': '0.3s',
    'transition_timing_function': 'ease',
    'transition_delay': '0s'
}

additional_styles = {
    'opacity': '1',
    'visibility': 'visible',
    'cursor': 'auto',
    'pointer_events': 'auto',
    'user_select': 'auto',
    'clip': 'auto',
    'clip_path': 'none',
    'filter': 'none',
    'backdrop_filter': 'none',
    'mix_blend_mode': 'normal',
    'isolation': 'auto'
}

# =============================================================================
#
# =============================================================================
Explanation
    1) Colors: Defines color properties for text, background, borders, and outlines.
    2) Fonts: Includes font family, size, weight, line height, letter spacing, text alignment, decoration, transformation, and shadow.
    3) Spacing: Covers margin and padding for all sides.
    4) Borders: Defines border properties including radius and outline.
    5) Layout: Handles display, position, float, clear, overflow, and z-index properties.
    6) Sizes: Sets width, height, max, and min constraints.
    7) Text Styles: Includes white space, word wrap, and text overflow properties.
    8) Box Shadow: Adds shadow effects to elements.
    9) Flexbox: Defines flexbox properties for flexible layouts.
    10) Grid: Defines grid properties for grid layouts.
    11) Animation: Manages animation properties.
    12) Transitions: Handles transitions between different states.
    13) Additional Properties: Includes other miscellaneous properties.
