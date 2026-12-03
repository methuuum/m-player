"""M Player native desktop prototype. Requires 64-bit VLC 3.x and PySide6."""
import os, sys, shutil, subprocess, webbrowser
from pathlib import Path
from urllib.parse import urlparse
from PySide6.QtCore import Qt, QTimer, QProcess, QPoint, QSettings
from PySide6.QtGui import QPixmap, QAction
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, QFrame, QLabel, QPushButton, QSlider, QFileDialog, QInputDialog, QComboBox, QListWidget, QMessageBox, QDialog, QCheckBox)
if sys.platform == 'win32':
    vlc_dir=Path(os.environ.get('VLC_HOME',r'C:\Program Files\VideoLAN\VLC'))
    if vlc_dir.exists():
        os.environ['VLC_PLUGIN_PATH']=str(vlc_dir/'plugins')
        os.environ['PYTHON_VLC_LIB_PATH']=str(vlc_dir/'libvlc.dll')
        dll_handle=os.add_dll_directory(str(vlc_dir))
import vlc

def fmt(ms):
    s=max(0,ms//1000); return f'{s//3600}:{s//60%60:02}:{s%60:02}' if s>=3600 else f'{s//60}:{s%60:02}'
class Seek(QSlider):
    def __init__(self,owner):
        super().__init__(Qt.Horizontal); self.owner=owner; self.setMouseTracking(True); self.setRange(0,1000)
    def mouseMoveEvent(self,e):
        self.owner.hover(e.position().x()/max(1,self.width()),e.globalPosition().toPoint()); super().mouseMoveEvent(e)
    def leaveEvent(self,e):
        self.owner.preview.hide(); self.owner.preview_timer.stop(); self.owner.hovering=False; super().leaveEvent(e)
class Title(QFrame):
    def __init__(self,owner):
        super().__init__(); self.owner=owner; self.drag=None; l=QHBoxLayout(self); l.setContentsMargins(8,2,5,2); l.addWidget(QLabel('◈  M Player   /   NATIVE ENGINE')); l.addStretch();
        for text,fn in [('−',owner.showMinimized),('□',owner.maximize),('×',owner.close)]:
            b=QPushButton(text); b.setFixedWidth(38); b.clicked.connect(fn); l.addWidget(b)
    def mousePressEvent(self,e):
        if e.button()==Qt.LeftButton: self.drag=e.globalPosition().toPoint()-self.owner.frameGeometry().topLeft()
    def mouseMoveEvent(self,e):
        if self.drag is not None and e.buttons()&Qt.LeftButton and not self.owner.isMaximized(): self.owner.move(e.globalPosition().toPoint()-self.drag)
    def mouseReleaseEvent(self,e): self.drag=None
    def mouseDoubleClickEvent(self,e): self.owner.maximize()
class Player(QWidget):
    def __init__(self):
        super().__init__(); self.setWindowTitle('M Player v0.2.0'); self.setWindowFlags(Qt.Window|Qt.FramelessWindowHint); self.resize(1100,680); self.setMinimumSize(450,300); self.setAcceptDrops(True)
        self.settings=QSettings('M Player','Desktop'); self.hardware=self.settings.value('hardware',True,type=bool); self.instance=vlc.Instance('--no-video-title-show','--avcodec-hw='+('any' if self.hardware else 'none')); self.player=self.instance.media_player_new(); self.source=''; self.queue=[]; self.index=-1; self.track_ids=[]; self.mini=False; self.normal_geometry=None; self.hovering=False; self.request=None; self.frame_request=None; self.frame_bytes=bytearray(); self.ffmpeg=shutil.which('ffmpeg') or (str(Path(sys.executable).parent/'ffmpeg.exe') if (Path(sys.executable).parent/'ffmpeg.exe').exists() else '')
        root=QVBoxLayout(self); root.setContentsMargins(10,8,10,10); root.addWidget(Title(self)); toolbar=QHBoxLayout(); root.addLayout(toolbar)
        for text,fn in [('Open files',self.open_files),('Open URL',self.open_url),('Equalizer',self.equalizer),('Mini',self.toggle_mini),('Settings',self.options)]: self.button(toolbar,text,fn)
        toolbar.addStretch(); self.engine=QLabel('VLC • HW '+('Auto' if self.hardware else 'Off')); toolbar.addWidget(self.engine)
        center=QHBoxLayout(); root.addLayout(center,1); self.surface=QFrame(); self.surface.setStyleSheet('background:#050509;border:1px solid #303044'); self.surface.setAttribute(Qt.WA_NativeWindow); center.addWidget(self.surface,1); self.list=QListWidget(); self.list.setMaximumWidth(265); self.list.itemDoubleClicked.connect(lambda _:self.play_index(self.list.currentRow())); center.addWidget(self.list)
        self.name=QLabel('Open media to start'); root.addWidget(self.name); self.seek=Seek(self); self.seek.sliderReleased.connect(self.seek_to); root.addWidget(self.seek); controls=QHBoxLayout(); root.addLayout(controls)
        self.button(controls,'⏮',lambda:self.play_index(self.index-1)); self.button(controls,'−10s',lambda:self.skip(-10000)); self.play_button=self.button(controls,'▶',self.toggle); self.button(controls,'+10s',lambda:self.skip(10000)); self.button(controls,'⏭',lambda:self.play_index(self.index+1)); self.time=QLabel('0:00 / 0:00'); controls.addWidget(self.time); controls.addStretch(); self.tracks=QComboBox(); self.tracks.setMinimumWidth(120); self.tracks.activated.connect(self.change_track); controls.addWidget(self.tracks); self.volume=QSlider(Qt.Horizontal); self.volume.setRange(0,100); self.volume.setValue(80); self.volume.setFixedWidth(85); self.volume.valueChanged.connect(self.player.audio_set_volume); controls.addWidget(self.volume); self.button(controls,'Full',self.fullscreen)
        self.status=QLabel('Ready • MKV / AVI / HEVC / 4K via installed VLC'); root.addWidget(self.status); self.timer=QTimer(self); self.timer.timeout.connect(self.tick); self.timer.start(300)
        self.preview=QLabel(None,Qt.ToolTip); self.preview.setFixedSize(190,128); self.preview.setAlignment(Qt.AlignCenter); self.preview.setStyleSheet('background:#171826;color:white;border:1px solid #9b8bff;border-radius:8px'); self.preview_timer=QTimer(self); self.preview_timer.setSingleShot(True); self.preview_timer.timeout.connect(self.extract_frame); self.process=QProcess(self); self.process.readyReadStandardOutput.connect(self.read_frame); self.process.finished.connect(self.frame_done); self.process.errorOccurred.connect(lambda _:self.preview.setText('Preview unavailable'))
        self.eq=vlc.AudioEqualizer(); self.eq_enabled=False; self.eq_values=[0.0]*10; self.eq.set_preamp(-4.0)
    def button(self,layout,text,fn):
        b=QPushButton(text); b.clicked.connect(fn); layout.addWidget(b); return b
    def maximize(self): self.showNormal() if self.isMaximized() else self.showMaximized()
    def open_files(self):
        paths,_=QFileDialog.getOpenFileNames(self,'Open media','','Media (*.mp4 *.mkv *.avi *.webm *.mov *.m4v *.mp3 *.flac *.wav *.m4a *.ts *.hevc);;All files (*)'); self.add(paths)
    def add(self,paths):
        if not paths:return
        first=len(self.queue); self.queue.extend(paths)
        for p in paths:self.list.addItem(Path(p).name if Path(p).is_file() else p)
        self.play_index(first)
    def open_url(self):
        u,ok=QInputDialog.getText(self,'Open URL','Direct media or public video page URL:')
        if not ok:return
        u=u.strip(); parsed=urlparse(u)
        if parsed.scheme not in ('http','https') or not parsed.hostname: QMessageBox.warning(self,'Invalid URL','Use an HTTP or HTTPS URL.'); return
        host=parsed.hostname.lower(); domains=('youtube.com','youtu.be','facebook.com','fb.watch','fb.com')
        if any(host==d or host.endswith('.'+d) for d in domains):
            QMessageBox.information(self,'Online provider','YouTube/Facebook webpage playback uses the separate web preview or original website. Native VLC supports direct media streams.'); webbrowser.open(u); return
        self.add([u])
    def play_index(self,i):
        if not 0<=i<len(self.queue):return
        self.index=i; self.source=self.queue[i]; self.list.setCurrentRow(i); self.player.stop(); self.track_ids=[]; self.tracks.clear(); self.hovering=False; self.preview.hide(); self.preview_timer.stop()
        if self.process.state()!=QProcess.NotRunning:self.process.kill()
        media=self.instance.media_new(self.source); self.player.set_media(media)
        if sys.platform=='win32':self.player.set_hwnd(int(self.surface.winId()))
        elif sys.platform.startswith('linux'):self.player.set_xwindow(int(self.surface.winId()))
        else:self.player.set_nsobject(int(self.surface.winId()))
        self.player.play(); self.player.audio_set_volume(self.volume.value()); self.player.set_equalizer(self.eq if self.eq_enabled else None); self.name.setText(Path(self.source).name if Path(self.source).is_file() else self.source); self.status.setText('Opening media…')
    def toggle(self):
        if not self.source:self.open_files(); return
        if self.player.get_state()==vlc.State.Ended:self.play_index(self.index)
        elif self.player.is_playing():self.player.pause()
        else:self.player.play()
    def skip(self,ms):
        if self.player.get_length()>0:self.player.set_time(max(0,min(self.player.get_length()-1,self.player.get_time()+ms)))
    def seek_to(self):
        if self.player.get_length()>0:self.player.set_position(self.seek.value()/1000)
    def tick(self):
        if not self.source:return
        length=self.player.get_length(); now=self.player.get_time(); state=self.player.get_state(); self.play_button.setText('Ⅱ' if self.player.is_playing() else '▶'); self.time.setText(fmt(now)+' / '+fmt(length))
        if not self.seek.isSliderDown() and length>0:self.seek.setValue(int(max(0,min(1000,now/length*1000))))
        try:
            tracks=self.player.audio_get_track_description() or []; ids=[i for i,_ in tracks]
            if ids!=self.track_ids:
                self.track_ids=ids; self.tracks.clear()
                for i,n in tracks:self.tracks.addItem(n.decode(errors='replace') if isinstance(n,bytes) else str(n),i)
            idx=self.tracks.findData(self.player.audio_get_track());
            if idx>=0:self.tracks.setCurrentIndex(idx)
        except Exception:pass
        if state==vlc.State.Error:self.status.setText('Playback failed • unsupported or inaccessible media')
        elif state==vlc.State.Ended:self.status.setText('Playback finished')
        else:self.status.setText(str(state).split('.')[-1]+' • VLC native engine')
    def change_track(self,i):
        track=self.tracks.itemData(i)
        if track is not None:self.player.audio_set_track(track)
    def equalizer(self):
        d=QDialog(self); d.setWindowTitle('10-band audio equalizer'); layout=QVBoxLayout(d); enabled=QCheckBox('Enable equalizer'); enabled.setChecked(self.eq_enabled); layout.addWidget(enabled); row=QHBoxLayout(); layout.addLayout(row); sliders=[]
        for i in range(10):
            col=QVBoxLayout(); row.addLayout(col); col.addWidget(QLabel(f'{vlc.libvlc_audio_equalizer_get_band_frequency(i):g} Hz')); slider=QSlider(Qt.Vertical); slider.setRange(-12,12); slider.setValue(int(self.eq_values[i])); slider.valueChanged.connect(lambda val,n=i:self.eq_change(n,val)); col.addWidget(slider); sliders.append(slider)
        enabled.toggled.connect(self.eq_toggle); self.button(layout,'Flat',lambda:[s.setValue(0) for s in sliders]); self.button(layout,'Close',d.accept); d.exec()
    def eq_toggle(self,on): self.eq_enabled=on; self.player.set_equalizer(self.eq if on else None)
    def eq_change(self,i,val): self.eq_values[i]=val; self.eq.set_amp_at_index(float(val),i); self.player.set_equalizer(self.eq if self.eq_enabled else None)
    def toggle_mini(self):
        self.mini=not self.mini
        if self.mini:self.normal_geometry=self.geometry(); self.showNormal(); self.list.hide(); self.resize(520,330); self.setWindowFlag(Qt.WindowStaysOnTopHint,True)
        else:self.list.show(); self.setWindowFlag(Qt.WindowStaysOnTopHint,False); self.setGeometry(self.normal_geometry)
        self.show()
    def fullscreen(self): self.showNormal() if self.isFullScreen() else self.showFullScreen()
    def options(self):
        d=QDialog(self); d.setWindowTitle('Settings'); l=QVBoxLayout(d); hw=QCheckBox('Hardware decoding (restart to apply)'); hw.setChecked(self.hardware); hw.toggled.connect(lambda on:self.settings.setValue('hardware',on)); l.addWidget(hw); l.addWidget(QLabel('Default player: register the built EXE, then choose M Player in Windows Settings.')); self.button(l,'Open Windows Default apps',self.default_apps); self.button(l,'Close',d.accept); d.exec()
    def default_apps(self):
        if sys.platform=='win32':os.startfile('ms-settings:defaultapps')
        else:QMessageBox.information(self,'Default apps','Use your system settings.')
    def hover(self,f,pos):
        length=self.player.get_length()
        if length<=0 or not self.source:return
        t=int(max(0,min(.999,f))*length); self.hovering=True; self.request=(self.source,t); self.preview.move(pos+QPoint(-90,-140)); self.preview.setText(fmt(t)+'\n'+('Loading preview…' if self.ffmpeg else 'Install FFmpeg for frames')); self.preview.show(); self.preview_timer.start(180)
    def extract_frame(self):
        if not self.hovering or not self.ffmpeg or not self.request:return
        if not Path(self.request[0]).is_file():self.preview.setText(fmt(self.request[1])+'\nLocal file previews only'); return
        if self.process.state()!=QProcess.NotRunning:self.preview_timer.start(120); return
        self.frame_request=self.request; self.frame_bytes.clear(); src,t=self.frame_request; self.process.start(self.ffmpeg,['-hide_banner','-loglevel','error','-ss',str(t/1000),'-i',src,'-frames:v','1','-vf','scale=180:100:force_original_aspect_ratio=decrease','-f','image2pipe','-vcodec','mjpeg','pipe:1'])
    def read_frame(self):self.frame_bytes.extend(bytes(self.process.readAllStandardOutput()))
    def frame_done(self,*_):
        self.read_frame()
        if not self.hovering or self.frame_request!=self.request:return
        p=QPixmap(); p.loadFromData(bytes(self.frame_bytes));
        if not p.isNull():self.preview.setPixmap(p)
        else:self.preview.setText(fmt(self.request[1])+'\nNo video frame')
    def dragEnterEvent(self,e):
        if e.mimeData().hasUrls():e.acceptProposedAction()
    def dropEvent(self,e):self.add([u.toLocalFile() for u in e.mimeData().urls() if u.isLocalFile()])
    def closeEvent(self,e):
        self.timer.stop(); self.preview.hide(); self.preview_timer.stop(); self.process.kill(); self.player.stop(); self.player.release(); self.instance.release(); e.accept()
if __name__=='__main__':
    app=QApplication(sys.argv); app.setStyleSheet('QWidget{background:#141622;color:#f4f5ff;font:14px Segoe UI;} QPushButton,QComboBox{background:#24263b;border:1px solid #41435b;border-radius:7px;padding:8px;} QPushButton:hover{background:#554a91;} QSlider::groove:horizontal{height:5px;background:#41435b;border-radius:2px;} QSlider::handle:horizontal{width:14px;margin:-5px 0;background:#a99aff;border-radius:7px;} QListWidget{background:#1c1e2b;border:1px solid #41435b;border-radius:8px;} QListWidget::item{padding:10px;} QListWidget::item:selected{background:#554a91;}');
    try:
        w=Player(); w.show(); args=[x for x in sys.argv[1:] if Path(x).is_file()]; w.add(args); sys.exit(app.exec())
    except Exception as e:QMessageBox.critical(None,'M Player startup error',str(e)+'\nInstall 64-bit VLC 3.x and check VLC_HOME.'); sys.exit(1)
