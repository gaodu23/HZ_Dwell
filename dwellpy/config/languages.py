"""Language configuration for Dwellpy multi-language support."""

# Available languages
LANGUAGES = {
    'zh_CN': '中文简体',
    'en_US': 'English'
}

# Translation dictionaries
TRANSLATIONS = {
    'zh_CN': {
        # Application
        'app_name': 'HZ_Dwell',
        
        # Main Window Buttons
        'btn_on_off': '开/关',
        'btn_left': '左键',
        'btn_double': '双击',
        'btn_drag': '拖动',
        'btn_right': '右键',
        'btn_copy': '复制',
        'btn_paste': '粘贴',
        'btn_scroll': '滚动',
        'btn_menu': '菜单',
        'btn_setup': '设置',
        'btn_move': '移动',
        'btn_exit': '退出',
        
        # Settings Dialog
        'settings_title': 'HZ_Dwell 设置',
        'settings_ok': '确定',
        
        # Settings Tabs
        'tab_dwell': '停留',
        'tab_visual': '视觉',
        'tab_scroll': '活动',
        'tab_menu': '菜单',
        'tab_general': '常规',
        
        # Dwell Settings
        'movement_detection': '移动检测',
        'movement_detection_desc': '鼠标光标在同一位置停留时允许的移动范围',
        'movement_threshold': '移动阈值 (像素):',
        'dwell_time': '停留时间',
        'dwell_time_desc': '光标必须保持静止多长时间才会触发点击',
        'dwell_time_seconds': '停留时间 (秒):',
        
        # Visual Settings
        'window_appearance': '窗口外观',
        'window_appearance_desc': '控制 HZ_Dwell 工具栏的外观和行为',
        'transparency': '透明度',
        'transparency_desc': '窗口透明度级别',
        'enable_transparency': '启用窗口透明度',
        'transparency_percent': '透明度 (%):',
        'click_feedback': '点击反馈',
        'click_feedback_desc': '显示点击位置和类型的视觉指示器',
        'enable_visible_clicks': '启用可见点击',
        'click_colors': '点击颜色:',
        'left_click': '左键点击',
        'right_click': '右键点击',
        'double_click': '双击',
        'drag_start': '拖动开始',
        'drag_end': '拖动结束',
        'middle_click': '中键点击',
        
        # Scroll Settings
        'scroll_widget': '滚动小部件',
        'scroll_widget_desc': '在光标附近显示的浮动滚动小部件，方便滚动操作',
        'enable_scroll_widget': '启用滚动小部件',
        'scroll_speed': '滚动速度:',
        'widget_delay': '小部件出现延迟:',
        'widget_delay_desc': '滚动小部件出现前的等待时间',
        'unlock_threshold': '小部件解锁阈值:',
        'unlock_threshold_desc': '光标必须离开小部件多远（像素）才能重新开始跟随',
        
        # Menu Settings
        'menu_item_size': '菜单项大小',
        'menu_item_size_desc': '调整圆形菜单项的大小',
        
        # General Settings
        'language_settings': '语言设置',
        'language_settings_desc': '选择界面语言',
        'interface_language': '界面语言:',
        'startup_behavior': '启动行为',
        'startup_behavior_desc': 'HZ_Dwell 首次启动时的行为方式',
        'activate_on_start': '启动时激活',
        'auto_start_system': '随系统自动启动',
        'manual_setup_warning': ' (在 macOS/Linux 上可能需要手动设置)',
        'ui_behavior': '界面行为',
        'ui_behavior_desc': '不使用时工具栏的行为方式',
        'contract_ui_idle': '空闲时收缩界面',
        'expansion_direction': '展开方向:',
        
        # Bottom Info
        'company_name': '河北弘兆航空科技有限公司',
        'version': '版本',
        
        # Exit Dialog
        'exit_confirm': '确定要退出吗?',
        'yes': '是',
        'no': '否',
        
        # Menu Items
        'menu_left': '左键',
        'menu_double': '双击',
        'menu_right': '右键',
        'menu_drag': '拖动',
        'menu_copy': '复制',
        'menu_paste': '粘贴',
        
        # Expansion Direction
        'expansion_auto': '自动（检测可用空间）',
        'expansion_horizontal': '水平（从左到右）',
        'expansion_vertical': '垂直（从上到下）',
        
        # Messages
        'restart_required': '需要重启',
        'restart_message': '语言更改将在下次启动时生效',
        'restart_now': '立即重启',
        'restart_later': '稍后重启',
    },
    
    'en_US': {
        # Application
        'app_name': 'HZ_Dwell',
        
        # Main Window Buttons
        'btn_on_off': 'On/Off',
        'btn_left': 'Left',
        'btn_double': 'Double',
        'btn_drag': 'Drag',
        'btn_right': 'Right',
        'btn_copy': 'Copy',
        'btn_paste': 'Paste',
        'btn_scroll': 'Scroll',
        'btn_menu': 'Menu',
        'btn_setup': 'Setup',
        'btn_move': 'Move',
        'btn_exit': 'Exit',
        
        # Settings Dialog
        'settings_title': 'HZ_Dwell Settings',
        'settings_ok': 'OK',
        
        # Settings Tabs
        'tab_dwell': 'Dwell',
        'tab_visual': 'Visual',
        'tab_scroll': 'Activity',
        'tab_menu': 'Menu',
        'tab_general': 'General',
        
        # Dwell Settings
        'movement_detection': 'Movement Detection',
        'movement_detection_desc': 'Movement threshold allowed during dwell detection',
        'movement_threshold': 'Movement Threshold (pixels):',
        'dwell_time': 'Dwell Time',
        'dwell_time_desc': 'How long the cursor must remain stationary to trigger a click',
        'dwell_time_seconds': 'Dwell Time (seconds):',
        
        # Visual Settings
        'window_appearance': 'Window Appearance',
        'window_appearance_desc': 'Control the appearance and behavior of HZ_Dwell toolbar',
        'transparency': 'Transparency',
        'transparency_desc': 'Window transparency level',
        'enable_transparency': 'Enable Window Transparency',
        'transparency_percent': 'Transparency (%):',
        'click_feedback': 'Click Feedback',
        'click_feedback_desc': 'Display visual indicators for click position and type',
        'enable_visible_clicks': 'Enable Visible Clicks',
        'click_colors': 'Click Colors:',
        'left_click': 'Left Click',
        'right_click': 'Right Click',
        'double_click': 'Double Click',
        'drag_start': 'Drag Start',
        'drag_end': 'Drag End',
        'middle_click': 'Middle Click',
        
        # Scroll Settings
        'scroll_widget': 'Scroll Widget',
        'scroll_widget_desc': 'Floating scroll widget that appears near the cursor for easy scrolling',
        'enable_scroll_widget': 'Enable Scroll Widget',
        'scroll_speed': 'Scroll Speed:',
        'widget_delay': 'Widget Appearance Delay:',
        'widget_delay_desc': 'Wait time before the scroll widget appears',
        'unlock_threshold': 'Widget Unlock Threshold:',
        'unlock_threshold_desc': 'How far (in pixels) the cursor must leave the widget to resume following',
        
        # Menu Settings
        'menu_item_size': 'Menu Item Size',
        'menu_item_size_desc': 'Adjust the size of circular menu items',
        
        # General Settings
        'language_settings': 'Language Settings',
        'language_settings_desc': 'Select interface language',
        'interface_language': 'Interface Language:',
        'startup_behavior': 'Startup Behavior',
        'startup_behavior_desc': 'How HZ_Dwell behaves when first launched',
        'activate_on_start': 'Activate on Launch',
        'auto_start_system': 'Automatically Start with System',
        'manual_setup_warning': ' (May require manual setup on macOS/Linux)',
        'ui_behavior': 'UI Behavior',
        'ui_behavior_desc': 'How the toolbar behaves when not in use',
        'contract_ui_idle': 'Contract UI When Idle',
        'expansion_direction': 'Expansion Direction:',
        
        # Bottom Info
        'company_name': 'Hebei Hongzhao Aviation Technology Co., Ltd.',
        'version': 'Version',
        
        # Exit Dialog
        'exit_confirm': 'Are you sure you want to exit?',
        'yes': 'Yes',
        'no': 'No',
        
        # Menu Items
        'menu_left': 'Left',
        'menu_double': 'Double',
        'menu_right': 'Right',
        'menu_drag': 'Drag',
        'menu_copy': 'Copy',
        'menu_paste': 'Paste',
        
        # Expansion Direction
        'expansion_auto': 'Auto (Detect Available Space)',
        'expansion_horizontal': 'Horizontal (Left to Right)',
        'expansion_vertical': 'Vertical (Top to Bottom)',
        
        # Messages
        'restart_required': 'Restart Required',
        'restart_message': 'Language change will take effect after restart',
        'restart_now': 'Restart Now',
        'restart_later': 'Restart Later',
    }
}

def get_text(key, language='zh_CN'):
    """Get translated text for the given key and language."""
    if language not in TRANSLATIONS:
        language = 'zh_CN'  # Default to Chinese
    
    return TRANSLATIONS[language].get(key, key)

def get_current_language():
    """Get the current language from settings."""
    try:
        import json
        import os
        from pathlib import Path
        
        # Try multiple locations for settings file
        possible_paths = [
            Path.home() / 'HZ_Dwell_settings.json',  # User home directory
            Path(__file__).parent.parent / 'HZ_Dwell_settings.json',  # dwellpy directory
            Path.cwd() / 'HZ_Dwell_settings.json',  # Current working directory
        ]
        
        for settings_file in possible_paths:
            if settings_file.exists():
                with open(settings_file, 'r', encoding='utf-8') as f:
                    settings = json.load(f)
                    return settings.get('language', 'zh_CN')
    except Exception as e:
        print(f"Error reading language setting: {e}")
    
    return 'zh_CN'  # Default to Chinese
