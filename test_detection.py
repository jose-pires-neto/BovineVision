import os
import subprocess

def test_yolo_detection():
    """Testa a execução do YOLO diretamente"""
    try:
        # Caminhos do Windows com barras invertidas
        darknet_exe = os.path.abspath('carcaca-detection\\darknet_src\\build\\darknet\\x64\\darknet_no_gpu.exe')
        data_file = os.path.abspath('carcaca-detection\\data\\carcaca.data')
        config_file = os.path.abspath('carcaca-detection\\cfg\\carcaca-yolov3-tiny.cfg')
        weights_file = os.path.abspath('carcaca-detection\\backup\\carcaca-yolov3-tiny_final.weights')

        print(f"Darknet exe: {darknet_exe}")
        print(f"Existe? {os.path.exists(darknet_exe)}")

        print(f"Data file: {data_file}")
        print(f"Existe? {os.path.exists(data_file)}")

        print(f"Config file: {config_file}")
        print(f"Existe? {os.path.exists(config_file)}")

        print(f"Weights file: {weights_file}")
        print(f"Existe? {os.path.exists(weights_file)}")

        # Tentar executar o comando básico
        cmd = [darknet_exe]
        print(f"Testando execução básica: {cmd}")

        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        print(f"Return code: {result.returncode}")
        print(f"STDOUT: {result.stdout}")
        print(f"STDERR: {result.stderr}")

    except Exception as e:
        print(f"Erro: {str(e)}")

if __name__ == '__main__':
    test_yolo_detection()