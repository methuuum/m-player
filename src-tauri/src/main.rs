#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]
use std::{path::{Path, PathBuf}, process::Command, sync::Mutex};
use tauri::{Manager, State};
use tauri_plugin_opener::OpenerExt;

const EXT: &[&str] = &["mp4","m4v","webm","mkv","avi","mov","wmv","mpeg","mpg","ts","m2ts","flv","mp3","m4a","aac","wav","flac","ogg","opus","wma"];
fn valid_media(p: &Path) -> bool { p.is_file() && p.extension().and_then(|x| x.to_str()).is_some_and(|x| EXT.contains(&x.to_ascii_lowercase().as_str())) }
#[derive(serde::Serialize)]
struct MediaItem { path: String, name: String, key: String, size: u64, audio: bool }
struct Startup(Mutex<Vec<String>>);
#[tauri::command]
fn startup_files(state: State<'_, Startup>) -> Result<Vec<String>, String> { Ok(std::mem::take(&mut *state.0.lock().map_err(|_| "Startup lock failed")?)) }
#[tauri::command]
fn media_items(app: tauri::AppHandle, paths: Vec<String>) -> Vec<MediaItem> {
    let scope = app.asset_protocol_scope();
    paths.into_iter().filter_map(|path| {
        let p = PathBuf::from(&path);
        if !scope.is_allowed(&p) || !valid_media(&p) { return None; }
        let meta = p.metadata().ok()?;
        let name = p.file_name()?.to_string_lossy().into_owned();
        let modified = meta.modified().ok().and_then(|t| t.duration_since(std::time::UNIX_EPOCH).ok()).map(|d| d.as_millis()).unwrap_or(0);
        let audio = matches!(p.extension()?.to_str()?.to_ascii_lowercase().as_str(), "mp3"|"m4a"|"aac"|"wav"|"flac"|"ogg"|"opus"|"wma");
        Some(MediaItem { path, key: format!("{}|{}|{}", name, meta.len(), modified), name, size: meta.len(), audio })
    }).collect()
}
fn web_url(s: &str) -> bool { url::Url::parse(s).is_ok_and(|u| matches!(u.scheme(), "http"|"https") && u.host_str().is_some()) }
#[tauri::command]
fn open_source(app: tauri::AppHandle, url: String) -> Result<(), String> {
    if !web_url(&url) { return Err("Only HTTP(S) links are supported".into()); }
    app.opener().open_url(url, None::<&str>).map_err(|e| e.to_string())
}
#[tauri::command]
fn default_apps() -> Result<(), String> {
    #[cfg(windows)] { Command::new("explorer.exe").arg("ms-settings:defaultapps").spawn().map(|_| ()).map_err(|e| e.to_string()) }
    #[cfg(not(windows))] { Err("Windows only".into()) }
}
#[tauri::command]
fn launch_vlc(app: tauri::AppHandle, source: String, hardware: bool) -> Result<(), String> {
    let p = Path::new(&source);
    if !web_url(&source) && !(p.is_absolute() && app.asset_protocol_scope().is_allowed(p) && valid_media(p)) { return Err("Select an authorized media file or HTTP(S) URL first".into()); }
    let vlc = ["ProgramW6432","ProgramFiles","ProgramFiles(x86)"].into_iter().filter_map(std::env::var_os).map(|root| PathBuf::from(root).join("VideoLAN").join("VLC").join("vlc.exe")).find(|p| p.is_file()).ok_or("Install VLC from videolan.org in the standard location first")?;
    Command::new(vlc).arg(if hardware { "--avcodec-hw=any" } else { "--avcodec-hw=none" }).arg("--").arg(source).spawn().map(|_| ()).map_err(|e| e.to_string())
}
fn main() {
    tauri::Builder::default().plugin(tauri_plugin_dialog::init()).plugin(tauri_plugin_opener::init())
      .setup(|app| {
        let mut paths = Vec::new();
        for arg in std::env::args_os().skip(1) {
            let p = PathBuf::from(arg);
            if p.is_absolute() && valid_media(&p) && app.asset_protocol_scope().allow_file(&p).is_ok() { paths.push(p.to_string_lossy().into_owned()); }
        }
        app.manage(Startup(Mutex::new(paths))); Ok(())
      })
      .invoke_handler(tauri::generate_handler![startup_files,media_items,open_source,default_apps,launch_vlc])
      .run(tauri::generate_context!()).expect("Failed to start M Player");
}
