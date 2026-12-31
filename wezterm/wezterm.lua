-- Ví dụ ~/.wezterm.lua: dùng lieu-dark / lieu-light, tự đổi theo chế độ sáng/tối của hệ thống.
-- Chép wezterm/colors/*.toml vào ~/.config/wezterm/colors/ (hoặc trỏ color_scheme_dirs vào repo).
local wezterm = require('wezterm')
local config = wezterm.config_builder()

config.color_scheme_dirs = { wezterm.home_dir .. '/.config/wezterm/colors' }

local function scheme_for(appearance)
  if appearance:find('Dark') then return 'lieu-dark' end
  return 'lieu-light'
end
config.color_scheme = scheme_for(wezterm.gui and wezterm.gui.get_appearance() or 'Dark')

-- Đổi theme ngay khi hệ thống đổi chế độ, không cần khởi động lại.
wezterm.on('window-config-reloaded', function(window)
  local overrides = window:get_config_overrides() or {}
  local want = scheme_for(window:get_appearance())
  if overrides.color_scheme ~= want then
    overrides.color_scheme = want
    window:set_config_overrides(overrides)
  end
end)

config.use_fancy_tab_bar = false   -- để màu tab_bar trong scheme có hiệu lực
return config
