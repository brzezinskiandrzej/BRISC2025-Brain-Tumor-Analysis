import argparse,json,sys,importlib.metadata as md
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--device',choices=['cuda','cpu'],default='cuda');a=ap.parse_args()
 import torch,torchvision,cv2,numpy,pandas,gradio,ultralytics,segmentation_models_pytorch,optuna,kagglehub
 from torchvision.ops import nms
 assert gradio.__version__=='6.5.1', 'Wymagana wersja Gradio 6.5.1'
 assert sys.version_info[:2]==(3,13), 'Użyj Python 3.13'
 device='cuda' if a.device=='cuda' else 'cpu'
 if device=='cuda' and not torch.cuda.is_available(): raise RuntimeError('CUDA unavailable: sprawdź sterownik NVIDIA, build PyTorch i kernel Jupyter. Tryb CPU: bash setup.sh cpu.')
 x=torch.ones((8,8),device=device);assert (x@x).sum().item()==512
 boxes=torch.tensor([[0.,0.,1.,1.],[0.,0.,1.,1.]],device=device);assert len(nms(boxes,torch.tensor([.9,.8],device=device),.5))==1
 print(json.dumps({'python':sys.version.split()[0],'torch':torch.__version__,'torchvision':torchvision.__version__,'cuda_runtime':torch.version.cuda,'device':device,'gpu':torch.cuda.get_device_name(0) if device=='cuda' else None,'architectures':torch.cuda.get_arch_list() if device=='cuda' else [],'gradio':gradio.__version__,'opencv':cv2.__version__,'imports':'OK','tensor_and_nms':'OK'},indent=2))
if __name__=='__main__': main()
