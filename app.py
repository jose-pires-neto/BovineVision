from flask import Flask, request, jsonify, render_template, send_from_directory
import os
import subprocess
import tempfile
import json
from werkzeug.utils import secure_filename
import cv2
import numpy as np

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Criar pasta de uploads se não existir
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('results', exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def run_yolo_detection(image_path):
    """Executa detecção YOLO na imagem"""
    try:
        # Converter para caminho absoluto
        abs_image_path = os.path.abspath(image_path)

        # Caminhos relativos (mais simples no Windows)
        darknet_exe = 'carcaca-detection\\darknet_src\\build\\darknet\\x64\\darknet_no_gpu.exe'
        data_file = 'carcaca-detection\\data\\carcaca.data'
        config_file = 'carcaca-detection\\cfg\\carcaca-yolov3-tiny.cfg'
        weights_file = 'carcaca-detection\\backup\\carcaca-yolov3-tiny_final.weights'

        # Verificar se os arquivos existem
        if not os.path.exists(darknet_exe):
            return False, f"Executável não encontrado: {darknet_exe}"
        if not os.path.exists(data_file):
            return False, f"Arquivo de dados não encontrado: {data_file}"
        if not os.path.exists(config_file):
            return False, f"Arquivo de configuração não encontrado: {config_file}"
        if not os.path.exists(weights_file):
            return False, f"Arquivo de pesos não encontrado: {weights_file}"

        # Construir comando como string (melhor para Windows)
        cmd_str = f'"{darknet_exe}" detector test "{data_file}" "{config_file}" "{weights_file}" "{abs_image_path}" -thresh 0.25 -dont_show'

        print(f"Executando comando: {cmd_str}")

        # Mudar para o diretório carcaca-detection para execução
        original_dir = os.getcwd()
        carcaca_dir = os.path.join(original_dir, 'carcaca-detection')

        # Ajustar caminhos relativos ao diretório carcaca-detection
        darknet_exe_rel = 'darknet_src\\build\\darknet\\x64\\darknet_no_gpu.exe'
        data_file_rel = 'data\\carcaca.data'
        config_file_rel = 'cfg\\carcaca-yolov3-tiny.cfg'
        weights_file_rel = 'backup\\carcaca-yolov3-tiny_final.weights'

        cmd_str_rel = f'"{darknet_exe_rel}" detector test "{data_file_rel}" "{config_file_rel}" "{weights_file_rel}" "{abs_image_path}" -thresh 0.001 -dont_show'

        print(f"Executando no diretório: {carcaca_dir}")
        print(f"Comando ajustado: {cmd_str_rel}")

        # Executar comando no diretório correto
        result = subprocess.run(cmd_str_rel, capture_output=True, text=True, shell=True, cwd=carcaca_dir)

        print(f"Return code: {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")

        return True, result.stdout + '\n' + result.stderr

    except Exception as e:
        print(f"Erro na execução: {str(e)}")
        return False, str(e)

def parse_yolo_output(output_text):
    """Extrai informações de detecção do output do YOLO"""
    detections = []
    lines = output_text.split('\n')

    print("=== DEBUG: Analisando output do YOLO ===")
    for i, line in enumerate(lines):
        print(f"Linha {i}: '{line.strip()}'")

        # Procurar por padrões de detecção
        if ':' in line and '%' in line:
            print(f"  -> Possível detecção encontrada: {line.strip()}")
            # Formato típico: "classe: 85%"
            parts = line.strip().split(':')
            if len(parts) >= 2:
                class_name = parts[0].strip()
                confidence_part = parts[1].strip()
                if '%' in confidence_part:
                    confidence = confidence_part.split('%')[0].strip()
                    try:
                        conf_value = float(confidence)
                        detections.append({
                            'class': class_name,
                            'confidence': conf_value
                        })
                        print(f"  -> Detecção adicionada: {class_name} ({conf_value}%)")
                    except ValueError:
                        print(f"  -> Erro ao converter confiança: {confidence}")
                        continue

        # Também procurar por outros formatos possíveis
        elif line.strip() and not line.startswith('layer') and not line.startswith('Loading') and not line.startswith('Total') and not line.startswith('Predicted'):
            if any(keyword in line.lower() for keyword in ['lesao', 'lesão', 'tipo']):
                print(f"  -> Linha com palavra-chave de lesão: {line.strip()}")

    print(f"=== Total de detecções encontradas: {len(detections)} ===")
    return detections

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'Nenhum arquivo enviado'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Nenhum arquivo selecionado'}), 400

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            print(f"Arquivo salvo em: {filepath}")

            # Executar detecção YOLO
            success, output = run_yolo_detection(filepath)

            detections = parse_yolo_output(output)

            # Verificar se foi gerada imagem com detecções
            predictions_img = 'predictions.jpg'
            result_img_path = None
            result_filename = None

            if os.path.exists(predictions_img):
                result_filename = f"result_{filename}"
                result_img_path = os.path.join('results', result_filename)
                os.rename(predictions_img, result_img_path)
                print(f"Imagem resultado salva em: {result_img_path}")

            return jsonify({
                'success': True,
                'detections': detections,
                'original_image': filename,
                'result_image': result_filename,
                'raw_output': output,
                'yolo_success': success
            })

        return jsonify({'error': 'Tipo de arquivo não permitido'}), 400

    except Exception as e:
        print(f"Erro geral no upload: {str(e)}")
        return jsonify({
            'success': False,
            'error': f"Erro interno: {str(e)}"
        }), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/results/<filename>')
def result_file(filename):
    return send_from_directory('results', filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)