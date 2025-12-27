import huggingface_hub as hf
from rich import print
import llama_cpp
import json


repo_id = "Qwen/Qwen2.5-1.5B-Instruct-GGUF"
filename = "qwen2.5-1.5b-instruct-q4_0.gguf"
CTX_N = 2048
GPU_N = 0

_model_instance = None

def get_model():

    global _model_instance

    if _model_instance is not None:
        return _model_instance

    print ("\n[dim]Loading model...[/dim]")

    try:

        model_path = hf.hf_hub_download(repo_id=repo_id, filename=filename)

        _model_instance = llama_cpp.Llama(
            model_path=model_path,
            n_ctx=CTX_N,
            n_gpu_layers=GPU_N,
            verbose=False
        )
        print ("\n[green]Model loaded successfully![/green]")
        return _model_instance
    
    except Exception as e:
        print(f"\n[red]Error loading model: {e}[/red]")
        raise e