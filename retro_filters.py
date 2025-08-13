# retro_filters.py - Extract your filter functions into this module

import subprocess
import logging

logger = logging.getLogger(__name__)

def get_decade_filter_config():
    """Return filter configurations for each decade with customization options"""
    return {
        '1900s': {
            'name': '1900s - Early Cinema',
            'description': 'Hand-cranked cameras, sepia tone, heavy scratches',
            'fps': 12,
            'max_height': 240,  # Changed from resolution to max_height
            'filters': [
                'colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131',  # Sepia
                'noise=alls=50:allf=t',  # Heavy noise
                'eq=brightness=0.2:contrast=1.4:gamma=1.3',
                'vignette=angle=PI/2:x=0.5:y=0.5',
                'fps=12'
            ],
            'customizable': True,
            'options': {
                'sepia_intensity': {'min': 0.5, 'max': 1.5, 'default': 1.0, 'label': 'Sepia Intensity'},
                'scratches_level': {'min': 30, 'max': 70, 'default': 50, 'label': 'Film Scratches'},
                'vignette_strength': {'min': 0.3, 'max': 1.0, 'default': 0.7, 'label': 'Vignette Effect'},
                'flicker_enabled': {'enabled': True, 'label': 'Film Flicker Effect'},
                'frame_rate': {'min': 8, 'max': 18, 'default': 12, 'label': 'Playback Speed (fps)'}
            }
        },
        '1910s': {
            'name': '1910s - Silent Films',
            'description': 'Charlie Chaplin era, flickering, title cards',
            'fps': 16,
            'max_height': 360,
            'filters': [
                'colorchannelmixer=.3:.6:.1:0:.3:.6:.1:0:.3:.6:.1',  # Monochrome
                'noise=alls=40:allf=t',
                'eq=brightness=0.15:contrast=1.35:gamma=1.25',
                'fps=16'
            ],
            'customizable': True,
            'options': {
                'contrast_level': {'min': 1.0, 'max': 2.0, 'default': 1.35, 'label': 'Film Contrast'},
                'grain_intensity': {'min': 20, 'max': 60, 'default': 40, 'label': 'Film Grain'},
                'flicker_enabled': {'enabled': True, 'label': 'Silent Film Flicker'},
                'title_card_enabled': {'enabled': False, 'label': 'Add Title Card'},
                'title_card_text': {'default': 'SILENT FILM', 'label': 'Title Card Text'}
            }
        },
        '1920s': {
            'name': '1920s - Jazz Age Films',
            'description': 'Art deco style, high contrast black & white',
            'fps': 18,
            'max_height': 480,
            'filters': [
                'hue=s=0',  # Remove all color
                'noise=alls=35:allf=t',
                'eq=brightness=0.1:contrast=1.3:gamma=1.2',
                'vignette=angle=PI/3',
                'fps=18'
            ],
            'customizable': True,
            'options': {
                'contrast_boost': {'min': 1.1, 'max': 1.8, 'default': 1.3, 'label': 'Art Deco Contrast'},
                'grain_level': {'min': 15, 'max': 50, 'default': 35, 'label': 'Film Grain'},
                'vignette_style': {'options': ['classic', 'art_deco', 'none'], 'default': 'classic', 'label': 'Vignette Style'},
                'glamour_glow': {'enabled': False, 'label': 'Hollywood Glamour Glow'}
            }
        },
        '1930s': {
            'name': '1930s - Golden Age',
            'description': 'Early talkies, soft focus, dramatic lighting',
            'fps': 24,
            'max_height': 540,
            'filters': [
                'hue=s=0',
                'noise=alls=25:allf=t',
                'eq=brightness=0.05:contrast=1.25:gamma=1.15',
                'gblur=sigma=0.5',  # Slight blur for dream-like quality
                'fps=24'
            ],
            'customizable': True,
            'options': {
                'soft_focus': {'min': 0.2, 'max': 1.5, 'default': 0.5, 'label': 'Soft Focus Intensity'},
                'dramatic_lighting': {'min': 0.8, 'max': 1.5, 'default': 1.25, 'label': 'Dramatic Contrast'},
                'film_quality': {'min': 10, 'max': 40, 'default': 25, 'label': 'Film Grain'},
                'golden_tone': {'enabled': False, 'label': 'Subtle Golden Tint'}
            }
        },
        '1940s': {
            'name': '1940s - War Era',
            'description': 'Film noir style, high contrast, dramatic shadows',
            'fps': 24,
            'max_height': 540,
            'filters': [
                'hue=s=0',
                'noise=alls=20:allf=t',
                'eq=brightness=0.0:contrast=1.4:gamma=1.1',
                'fps=24'
            ],
            'customizable': True,
            'options': {
                'noir_contrast': {'min': 1.2, 'max': 2.0, 'default': 1.4, 'label': 'Film Noir Contrast'},
                'shadow_depth': {'min': -0.3, 'max': 0.1, 'default': 0.0, 'label': 'Shadow Intensity'},
                'film_grain': {'min': 10, 'max': 35, 'default': 20, 'label': 'Wartime Film Quality'},
                'cigarette_haze': {'enabled': False, 'label': 'Atmospheric Haze Effect'}
            }
        },
        '1950s': {
            'name': '1950s - Technicolor Era',
            'description': 'Early color films, saturated colors, film grain',
            'fps': 24,
            'max_height': 540,
            'filters': [
                'colorbalance=rs=0.1:gs=-0.05:bs=-0.1',  # Fixed: Better color grading
                'hue=s=1.3:h=5',  # Boosted saturation
                'noise=alls=18:allf=t',
                'eq=brightness=0.08:contrast=1.2',
                'fps=24'
            ],
            'customizable': True,
            'options': {
                'technicolor_saturation': {'min': 1.0, 'max': 2.0, 'default': 1.3, 'label': 'Technicolor Saturation'},
                'color_shift': {'min': -10, 'max': 15, 'default': 5, 'label': 'Color Temperature Shift'},
                'film_grain': {'min': 8, 'max': 30, 'default': 18, 'label': 'Color Film Grain'},
                'vibrant_reds': {'enabled': True, 'label': 'Enhanced Red Channel'},
                'golden_glow': {'enabled': False, 'label': 'Hollywood Golden Glow'}
            }
        },
        '1960s': {
            'name': '1960s - Kodachrome',
            'description': 'Vibrant colors, slight oversaturation, film texture',
            'fps': 24,
            'max_height': 720,
            'filters': [
                'colorbalance=rs=0.1:gs=0.05:bs=-0.05',  # Fixed: Gentle warm tone instead of curves
                'hue=s=1.2:h=-3',
                'noise=alls=15:allf=t',
                'eq=brightness=0.05:contrast=1.15',
                'fps=24'
            ],
            'customizable': True,
            'options': {
                'kodachrome_look': {'min': 1.0, 'max': 1.8, 'default': 1.2, 'label': 'Kodachrome Saturation'},
                'warm_tone': {'min': -8, 'max': 5, 'default': -3, 'label': 'Warm Color Cast'},
                'film_texture': {'min': 5, 'max': 25, 'default': 15, 'label': 'Film Texture'},
                'psychedelic_boost': {'enabled': False, 'label': 'Psychedelic Color Boost'},
                'fade_edges': {'enabled': False, 'label': 'Vintage Photo Fade'}
            }
        },
        '1970s': {
            'name': '1970s - Super 8 / 16mm',
            'description': 'Home movies, warm tones, heavy grain',
            'fps': 18,
            'max_height': 720,
            'filters': [
                'colorbalance=rs=0.05:gs=0.1:bs=-0.2',  # Fixed: Warm tone using colorbalance
                'hue=s=0.9:h=-8',
                'noise=alls=22:allf=t',
                'vignette=angle=PI/4',
                'eq=brightness=0.06:contrast=1.12',
                'fps=18'
            ],
            'customizable': True,
            'options': {
                'super8_grain': {'min': 10, 'max': 40, 'default': 22, 'label': 'Super 8 Grain'},
                'warm_vintage': {'min': -15, 'max': 0, 'default': -8, 'label': 'Warm Vintage Tone'},
                'home_movie_feel': {'min': 0.7, 'max': 1.2, 'default': 0.9, 'label': 'Home Movie Saturation'},
                'light_leaks': {'enabled': False, 'label': 'Light Leak Effects'},
                'handheld_shake': {'enabled': False, 'label': 'Handheld Camera Shake'}
            }
        },
        '1980s': {
            'name': '1980s - VHS Era',
            'description': 'VHS tapes, scanlines, color bleeding, timestamps',
            'fps': 25,
            'max_height': 480,
            'filters': [
                'colorbalance=rs=0.1:gs=0.1:bs=0.1',  # Fixed: Subtle color adjustment
                'noise=alls=12:allf=t',
                'hue=s=1.25:h=8',
                'eq=brightness=0.03:contrast=1.08',
                'fps=25'
            ],
            'customizable': True,
            'options': {
                'static_level': {'min': 5, 'max': 25, 'default': 12, 'label': 'VHS Static'},
                'color_bleeding': {'min': 1.0, 'max': 1.8, 'default': 1.25, 'label': 'Color Bleeding'},
                'timestamp_enabled': {'enabled': True, 'label': 'VHS Timestamp'},
                'timestamp_text': {'default': '12/25/85 14:30', 'label': 'Custom Timestamp'},
                'scanlines_enabled': {'enabled': True, 'label': 'VHS Scanlines'},
                'tracking_issues': {'enabled': False, 'label': 'Tracking Problems'}
            }
        },
        '1990s': {
            'name': '1990s - Camcorder',
            'description': 'Digital camcorders, auto-focus hunting, date stamps',
            'fps': 30,
            'max_height': 480,
            'filters': [
                'colorbalance=rs=0.05:gs=0.05:bs=0.05',  # Fixed: Subtle digital look
                'noise=alls=8:allf=t',
                'hue=s=1.1:h=2',
                'eq=brightness=0.02:contrast=1.05',
                'fps=30'
            ],
            'customizable': True,
            'options': {
                'digital_noise': {'min': 3, 'max': 15, 'default': 8, 'label': 'Digital Artifacts'},
                'camcorder_saturation': {'min': 0.9, 'max': 1.4, 'default': 1.1, 'label': 'Camcorder Color'},
                'timestamp_enabled': {'enabled': True, 'label': 'Digital Date Stamp'},
                'timestamp_text': {'default': '12/25/1995 14:30:45', 'label': 'Custom Date/Time'},
                'auto_focus_enabled': {'enabled': True, 'label': 'Auto-focus Hunting'},
                'zoom_artifacts': {'enabled': False, 'label': 'Digital Zoom Artifacts'}
            }
        }
    }

def build_filter_command(decade, custom_options=None):
    """Build FFmpeg filter command for specific decade with customizations"""
    config = get_decade_filter_config()[decade]
    filters = config['filters'].copy()
    
    
    # Add aspect-ratio preserving scaling
    if 'max_height' in config:
        max_height = config['max_height']
        filters.append(f"scale=-1:{max_height}")
    
    return ','.join(filters)

def process_video_with_ffmpeg(input_path, output_path, decade, custom_options=None):
    try:
        filter_string = build_filter_command(decade, custom_options)
        cmd = [
            'ffmpeg', '-i', input_path, '-vf', filter_string,
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '23',
            '-c:a', 'aac', '-b:a', '128k', '-y', output_path
        ]
        
        logger.info(f"Processing with {decade} filter")
        logger.info(f"Custom options: {custom_options}")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.returncode == 0, result.stderr if result.returncode != 0 else "Success"
    except Exception as e:
        return False, str(e)

# HTML template
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MikeFlix - Retro Video Filters</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; 
            background: #000000;
            min-height: 100vh; 
            color: #ffffff; 
        }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; margin-bottom: 40px; }
        .header h1 { 
            font-size: 2.8em; 
            margin-bottom: 10px; 
            background: linear-gradient(45deg, #ff6b6b, #ffd93d, #6bcf7f, #4ecdc4);
            background-size: 300% 300%;
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: gradient 3s ease infinite;
        }
        .header p {
            color: #cccccc;
        }
        .header p small {
            color: #888888;
        }
        @keyframes gradient {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        .section { 
            background: #1a1a1a;
            border-radius: 20px; 
            padding: 30px; 
            margin-bottom: 30px; 
            border: 1px solid #333333; 
        }
        .section h2 {
            color: #ffffff;
            margin-bottom: 20px;
        }
        .upload-area { 
            border: 2px dashed #444444; 
            border-radius: 15px; 
            padding: 40px; 
            text-align: center; 
            cursor: pointer; 
            transition: all 0.3s ease; 
            background: #222222;
        }
        .upload-area:hover { 
            border-color: #666666; 
            background: #2a2a2a; 
        }
        .upload-area p {
            color: #ffffff;
        }
        .upload-area p small {
            color: #cccccc;
        }
        .decade-grid { 
            display: grid; 
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); 
            gap: 15px; 
            margin-top: 20px; 
        }
        .decade-option { 
            background: #222222; 
            border: 2px solid #333333; 
            border-radius: 15px; 
            padding: 20px; 
            cursor: pointer; 
            transition: all 0.3s ease; 
            text-align: center; 
            position: relative;
        }
        .decade-option:hover { 
            background: #2a2a2a; 
            border-color: #555555;
        }
        .decade-option.selected { 
            border-color: #4ecdc4; 
            background: #1a3330; 
        }
        .decade-option h3 { 
            margin-bottom: 8px; 
            font-size: 1.1em; 
            color: #ffffff;
        }
        .decade-option p { 
            font-size: 0.85em; 
            color: #cccccc; 
        }
        .customization-panel {
            display: none;
            background: #1a1a1a;
            border-radius: 15px;
            padding: 25px;
            margin-top: 25px;
            border: 1px solid #333333;
            max-height: 500px;
            overflow-y: auto;
        }
        .customization-panel.active { display: block; }
        .custom-group {
            margin-bottom: 20px;
        }
        .custom-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 500;
            font-size: 0.95em;
            color: #ffffff;
        }
        .custom-input {
            width: 100%;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #444444;
            background: #222222;
            color: #ffffff;
            font-size: 14px;
        }
        .custom-input::placeholder { color: #888888; }
        .slider-container {
            display: flex;
            align-items: center;
            gap: 15px;
            margin-top: 8px;
        }
        .slider-container span {
            color: #cccccc;
        }
        .slider {
            flex: 1;
            height: 6px;
            border-radius: 3px;
            background: #333333;
            outline: none;
            -webkit-appearance: none;
        }
        .slider::-webkit-slider-thumb {
            -webkit-appearance: none;
            appearance: none;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: #4ecdc4;
            cursor: pointer;
        }
        .slider::-moz-range-thumb {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: #4ecdc4;
            cursor: pointer;
            border: none;
        }
        .checkbox-container {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-top: 8px;
        }
        .checkbox-container input[type="checkbox"] {
            width: 18px;
            height: 18px;
            accent-color: #4ecdc4;
        }
        .checkbox-container label {
            color: #ffffff;
        }
        .select-container {
            margin-top: 8px;
        }
        .custom-select {
            width: 100%;
            padding: 10px;
            border-radius: 8px;
            border: 1px solid #444444;
            background: #222222;
            color: #ffffff;
            font-size: 14px;
        }
        .custom-select option {
            background: #222222;
            color: #ffffff;
        }
        .slider-value {
            min-width: 45px;
            text-align: center;
            font-weight: bold;
            background: #333333;
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 0.9em;
            color: #ffffff;
        }
        .process-btn { 
            background: linear-gradient(45deg, #ff6b6b, #4ecdc4); 
            border: none; 
            border-radius: 50px; 
            padding: 15px 40px; 
            font-size: 1.1em; 
            font-weight: bold; 
            color: white; 
            cursor: pointer; 
            width: 100%; 
            margin-top: 20px; 
            transition: all 0.3s ease;
        }
        .process-btn:hover { transform: translateY(-2px); }
        .process-btn:disabled { 
            opacity: 0.6; 
            cursor: not-allowed; 
            transform: none; 
            background: #444444;
        }
        .video-preview { 
            width: 100%; 
            max-width: 600px; 
            border-radius: 15px; 
            margin: 20px auto; 
            display: block; 
            background: #000000;
        }
        .download-btn { 
            background: linear-gradient(45deg, #2ecc71, #27ae60); 
            border: none; 
            border-radius: 50px; 
            padding: 12px 30px; 
            color: white; 
            text-decoration: none; 
            display: inline-block; 
            margin-top: 15px; 
            transition: all 0.3s ease;
        }
        .download-btn:hover { transform: translateY(-2px); }
        .hidden { display: none; }
        .progress-bar {
            width: 100%;
            height: 8px;
            background: #333333;
            border-radius: 4px;
            overflow: hidden;
            margin: 15px 0;
        }
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #4ecdc4, #44a08d);
            width: 0%;
            transition: width 0.3s ease;
        }
        .customization-header {
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 20px;
            padding-bottom: 15px;
            border-bottom: 1px solid #333333;
        }
        .customization-header h3 {
            color: #ffffff;
        }
        .customization-header span {
            color: #cccccc;
        }
        .decade-badge {
            background: linear-gradient(45deg, #4ecdc4, #44a08d);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: bold;
            color: #ffffff;
        }
        #fileInfo {
            margin-top: 15px;
            padding: 10px;
            background: #222222;
            border-radius: 8px;
            border: 1px solid #333333;
        }
        #fileInfo p {
            color: #ffffff;
        }
        #statusText {
            color: #cccccc;
            text-align: center;
            margin-top: 15px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>MikeFlix - Retro Video Filters</h1>
            <p>Apply decade-authentic filters to videos</p>
            <p><small>From 1900s silent films to 1990s camcorders</small></p>
        </div>
        
        <div class="section">
            <h2>Upload Video</h2>
            <div class="upload-area" id="uploadArea">
                <p>Drop your video here or click to browse</p>
                <p><small>Supports MP4, MOV, AVI, WebM</small></p>
                <input type="file" id="fileInput" accept="video/*" style="display: none;">
            </div>
            <div id="fileInfo" class="hidden">
                <p><strong>Selected:</strong> <span id="fileName"></span></p>
            </div>
        </div>
        
        <div class="section">
            <h2>Choose Decade</h2>
            <div class="decade-grid" id="decadeGrid">
                <!-- Decade options will be populated by JavaScript -->
            </div>
            
            <!-- Enhanced Customization Panel for All Decades -->
            <div class="customization-panel" id="customizationPanel">
                <div class="customization-header">
                    <h3>Customize </h3>
                    <span class="decade-badge" id="selectedDecadeBadge">1980s</span>
                    <span>Filter</span>
                </div>
                <div id="customizationOptions">
                    <!-- Dynamic customization options will be populated here -->
                </div>
            </div>
            
            <button class="process-btn" id="processBtn" disabled>Apply Decade Filter</button>
            
            <div class="progress-bar hidden" id="progressBar">
                <div class="progress-fill" id="progressFill"></div>
            </div>
            <p id="statusText"></p>
        </div>
        
        <div class="section hidden" id="resultSection">
            <h2>Time-Traveled Video</h2>
            <video class="video-preview" id="processedVideo" controls></video>
            <div style="text-align: center;">
                <a class="download-btn" id="downloadBtn" download>Download Vintage Video</a>
            </div>
        </div>
    </div>
    
    <script>
        let selectedFile = null;
        let selectedDecade = '1980s';
        
        const decades = {
            '1900s': { name: '1900s - Early Cinema', desc: 'Hand-cranked cameras, sepia tone' },
            '1910s': { name: '1910s - Silent Films', desc: 'Charlie Chaplin era, flickering' },
            '1920s': { name: '1920s - Jazz Age', desc: 'Art deco, high contrast B&W' },
            '1930s': { name: '1930s - Golden Age', desc: 'Early talkies, soft focus' },
            '1940s': { name: '1940s - War Era', desc: 'Film noir, dramatic shadows' },
            '1950s': { name: '1950s - Technicolor', desc: 'Early color films, saturated' },
            '1960s': { name: '1960s - Kodachrome', desc: 'Vibrant colors, film texture' },
            '1970s': { name: '1970s - Super 8', desc: 'Home movies, warm tones' },
            '1980s': { name: '1980s - VHS Era', desc: 'Scanlines, color bleeding' },
            '1990s': { name: '1990s - Camcorder', desc: 'Digital artifacts, date stamps' }
        };
        
        // Enhanced decade configurations with customization options
        const decadeConfigs = {
            '1900s': {
                sepia_intensity: { min: 0.5, max: 1.5, default: 1.0, label: 'Sepia Intensity' },
                scratches_level: { min: 30, max: 70, default: 50, label: 'Film Scratches' },
                vignette_strength: { min: 0.3, max: 1.0, default: 0.7, label: 'Vignette Effect' },
                flicker_enabled: { enabled: true, label: 'Film Flicker Effect' },
                frame_rate: { min: 8, max: 18, default: 12, label: 'Playback Speed (fps)' }
            },
            '1910s': {
                contrast_level: { min: 1.0, max: 2.0, default: 1.35, label: 'Film Contrast' },
                grain_intensity: { min: 20, max: 60, default: 40, label: 'Film Grain' },
                flicker_enabled: { enabled: true, label: 'Silent Film Flicker' },
                title_card_enabled: { enabled: false, label: 'Add Title Card' },
                title_card_text: { default: 'SILENT FILM', label: 'Title Card Text' }
            },
            '1920s': {
                contrast_boost: { min: 1.1, max: 1.8, default: 1.3, label: 'Art Deco Contrast' },
                grain_level: { min: 15, max: 50, default: 35, label: 'Film Grain' },
                vignette_style: { options: ['classic', 'art_deco', 'none'], default: 'classic', label: 'Vignette Style' },
                glamour_glow: { enabled: false, label: 'Hollywood Glamour Glow' }
            },
            '1930s': {
                soft_focus: { min: 0.2, max: 1.5, default: 0.5, label: 'Soft Focus Intensity' },
                dramatic_lighting: { min: 0.8, max: 1.5, default: 1.25, label: 'Dramatic Contrast' },
                film_quality: { min: 10, max: 40, default: 25, label: 'Film Grain' },
                golden_tone: { enabled: false, label: 'Subtle Golden Tint' }
            },
            '1940s': {
                noir_contrast: { min: 1.2, max: 2.0, default: 1.4, label: 'Film Noir Contrast' },
                shadow_depth: { min: -0.3, max: 0.1, default: 0.0, label: 'Shadow Intensity' },
                film_grain: { min: 10, max: 35, default: 20, label: 'Wartime Film Quality' },
                cigarette_haze: { enabled: false, label: 'Atmospheric Haze Effect' }
            },
            '1950s': {
                technicolor_saturation: { min: 1.0, max: 2.0, default: 1.3, label: 'Technicolor Saturation' },
                color_shift: { min: -10, max: 15, default: 5, label: 'Color Temperature Shift' },
                film_grain: { min: 8, max: 30, default: 18, label: 'Color Film Grain' },
                vibrant_reds: { enabled: true, label: 'Enhanced Red Channel' },
                golden_glow: { enabled: false, label: 'Hollywood Golden Glow' }
            },
            '1960s': {
                kodachrome_look: { min: 1.0, max: 1.8, default: 1.2, label: 'Kodachrome Saturation' },
                warm_tone: { min: -8, max: 5, default: -3, label: 'Warm Color Cast' },
                film_texture: { min: 5, max: 25, default: 15, label: 'Film Texture' },
                psychedelic_boost: { enabled: false, label: 'Psychedelic Color Boost' },
                fade_edges: { enabled: false, label: 'Vintage Photo Fade' }
            },
            '1970s': {
                super8_grain: { min: 10, max: 40, default: 22, label: 'Super 8 Grain' },
                warm_vintage: { min: -15, max: 0, default: -8, label: 'Warm Vintage Tone' },
                home_movie_feel: { min: 0.7, max: 1.2, default: 0.9, label: 'Home Movie Saturation' },
                light_leaks: { enabled: false, label: 'Light Leak Effects' },
                handheld_shake: { enabled: false, label: 'Handheld Camera Shake' }
            },
            '1980s': {
                static_level: { min: 5, max: 25, default: 12, label: 'VHS Static' },
                color_bleeding: { min: 1.0, max: 1.8, default: 1.25, label: 'Color Bleeding' },
                timestamp_enabled: { enabled: true, label: 'VHS Timestamp' },
                timestamp_text: { default: '12/25/85 14:30', label: 'Custom Timestamp' },
                scanlines_enabled: { enabled: true, label: 'VHS Scanlines' },
                tracking_issues: { enabled: false, label: 'Tracking Problems' }
            },
            '1990s': {
                digital_noise: { min: 3, max: 15, default: 8, label: 'Digital Artifacts' },
                camcorder_saturation: { min: 0.9, max: 1.4, default: 1.1, label: 'Camcorder Color' },
                timestamp_enabled: { enabled: true, label: 'Digital Date Stamp' },
                timestamp_text: { default: '12/25/1995 14:30:45', label: 'Custom Date/Time' },
                auto_focus_enabled: { enabled: true, label: 'Auto-focus Hunting' },
                zoom_artifacts: { enabled: false, label: 'Digital Zoom Artifacts' }
            }
        };
        
        // Populate decade grid
        const decadeGrid = document.getElementById('decadeGrid');
        Object.entries(decades).forEach(([decade, info]) => {
            const option = document.createElement('div');
            option.className = `decade-option ${decade === '1980s' ? 'selected' : ''}`;
            option.dataset.decade = decade;
            option.innerHTML = `<h3>${info.name}</h3><p>${info.desc}</p>`;
            decadeGrid.appendChild(option);
            
            option.addEventListener('click', () => {
                document.querySelectorAll('.decade-option').forEach(o => o.classList.remove('selected'));
                option.classList.add('selected');
                selectedDecade = decade;
                updateCustomizationPanel();
            });
        });
        
        // File upload handling
        const uploadArea = document.getElementById('uploadArea');
        const fileInput = document.getElementById('fileInput');
        const fileInfo = document.getElementById('fileInfo');
        const fileName = document.getElementById('fileName');
        const processBtn = document.getElementById('processBtn');
        
        uploadArea.addEventListener('click', () => fileInput.click());
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.style.background = 'rgba(255, 255, 255, 0.1)';
        });
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.style.background = '';
        });
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.style.background = '';
            const files = e.dataTransfer.files;
            if (files.length > 0 && files[0].type.startsWith('video/')) {
                handleFileSelection(files[0]);
            }
        });
        
        fileInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file && file.type.startsWith('video/')) {
                handleFileSelection(file);
            }
        });
        
        function handleFileSelection(file) {
            selectedFile = file;
            fileName.textContent = file.name;
            fileInfo.classList.remove('hidden');
            processBtn.disabled = false;
        }
        
        // Enhanced customization panel
        function updateCustomizationPanel() {
            const panel = document.getElementById('customizationPanel');
            const badge = document.getElementById('selectedDecadeBadge');
            const optionsContainer = document.getElementById('customizationOptions');
            
            badge.textContent = selectedDecade;
            panel.classList.add('active');
            
            // Clear existing options
            optionsContainer.innerHTML = '';
            
            // Get configuration for selected decade
            const config = decadeConfigs[selectedDecade];
            if (!config) return;
            
            // Generate options dynamically
            Object.entries(config).forEach(([optionKey, optionConfig]) => {
                const groupDiv = document.createElement('div');
                groupDiv.className = 'custom-group';
                
                if (optionConfig.min !== undefined && optionConfig.max !== undefined) {
                    // Slider input
                    groupDiv.innerHTML = `
                        <label for="${optionKey}">${optionConfig.label}</label>
                        <div class="slider-container">
                            <span>Min</span>
                            <input type="range" id="${optionKey}" class="slider" 
                                   min="${optionConfig.min}" max="${optionConfig.max}" 
                                   value="${optionConfig.default}" step="0.1">
                            <span>Max</span>
                            <span class="slider-value" id="${optionKey}_value">${optionConfig.default}</span>
                        </div>
                    `;
                    
                    // Add event listener for slider
                    setTimeout(() => {
                        const slider = document.getElementById(optionKey);
                        const valueSpan = document.getElementById(`${optionKey}_value`);
                        slider.addEventListener('input', (e) => {
                            valueSpan.textContent = parseFloat(e.target.value).toFixed(1);
                        });
                    }, 0);
                    
                } else if (optionConfig.options) {
                    // Select dropdown
                    const optionsHtml = optionConfig.options.map(opt => 
                        `<option value="${opt}" ${opt === optionConfig.default ? 'selected' : ''}>${opt.replace('_', ' ').toUpperCase()}</option>`
                    ).join('');
                    
                    groupDiv.innerHTML = `
                        <label for="${optionKey}">${optionConfig.label}</label>
                        <div class="select-container">
                            <select id="${optionKey}" class="custom-select">
                                ${optionsHtml}
                            </select>
                        </div>
                    `;
                    
                } else if (optionConfig.enabled !== undefined) {
                    // Checkbox
                    groupDiv.innerHTML = `
                        <div class="checkbox-container">
                            <input type="checkbox" id="${optionKey}" ${optionConfig.enabled ? 'checked' : ''}>
                            <label for="${optionKey}">${optionConfig.label}</label>
                        </div>
                    `;
                    
                } else if (optionConfig.default !== undefined && typeof optionConfig.default === 'string') {
                    // Text input
                    groupDiv.innerHTML = `
                        <label for="${optionKey}">${optionConfig.label}</label>
                        <input type="text" id="${optionKey}" class="custom-input" 
                               value="${optionConfig.default}" placeholder="${optionConfig.label}">
                    `;
                }
                
                optionsContainer.appendChild(groupDiv);
            });
        }
        
        // Collect custom options
        function getCustomOptions() {
            const config = decadeConfigs[selectedDecade];
            if (!config) return null;
            
            const customOptions = {};
            
            Object.keys(config).forEach(optionKey => {
                const element = document.getElementById(optionKey);
                if (element) {
                    if (element.type === 'checkbox') {
                        customOptions[optionKey] = element.checked;
                    } else if (element.type === 'range') {
                        customOptions[optionKey] = parseFloat(element.value);
                    } else {
                        customOptions[optionKey] = element.value;
                    }
                }
            });
            
            return customOptions;
        }
        
        // Process video
        processBtn.addEventListener('click', async () => {
            if (!selectedFile) return;
            
            const progressBar = document.getElementById('progressBar');
            const progressFill = document.getElementById('progressFill');
            const statusText = document.getElementById('statusText');
            const resultSection = document.getElementById('resultSection');
            
            processBtn.disabled = true;
            progressBar.classList.remove('hidden');
            statusText.textContent = `Applying ${selectedDecade} filter with custom settings...`;
            progressFill.style.width = '30%';
            
            try {
                const formData = new FormData();
                formData.append('video', selectedFile);
                formData.append('decade', selectedDecade);
                
                // Add customization options
                const customOptions = getCustomOptions();
                if (customOptions) {
                    formData.append('custom_options', JSON.stringify(customOptions));
                }
                
                progressFill.style.width = '60%';
                statusText.textContent = 'Processing video with vintage effects...';
                
                const response = await fetch('/api/process-video', {
                    method: 'POST',
                    body: formData
                });
                
                if (response.ok) {
                    progressFill.style.width = '100%';
                    statusText.textContent = 'Complete! ✨ Your vintage masterpiece is ready!';
                    
                    const blob = await response.blob();
                    const videoUrl = URL.createObjectURL(blob);
                    
                    document.getElementById('processedVideo').src = videoUrl;
                    document.getElementById('downloadBtn').href = videoUrl;
                    document.getElementById('downloadBtn').download = `${selectedDecade}-vintage-${Date.now()}.mp4`;
                    
                    resultSection.classList.remove('hidden');
                } else {
                    throw new Error('Processing failed');
                }
            } catch (error) {
                statusText.textContent = 'Error: ' + error.message;
                progressFill.style.width = '0%';
            }
            
            processBtn.disabled = false;
            setTimeout(() => {
                progressBar.classList.add('hidden');
            }, 3000);
        });
        
        // Initialize
        updateCustomizationPanel();
    </script>
</body>
</html>
'''