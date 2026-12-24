import os
import json
import folder_paths
import re
from typing import Dict
import comfy.model_management as mm
import comfy.sd
import torch
from datetime import datetime
from nodes import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

#==============================================================================#
#class amCheckpointLoader:
#    @classmethod
#    def INPUT_TYPES(s):
#        return {"required": { "config_name": (folder_paths.get_filename_list("configs"), ),
#                              "ckpt_name": ("STRING",)}}
#    RETURN_TYPES = ("MODEL", "CLIP", "VAE")
#    FUNCTION = "load_checkpoint"

#    CATEGORY = "MM/loaders"
#    DEPRECATED = True

#    def load_checkpoint(self, config_name, ckpt_name):
#        config_path = folder_paths.get_full_path("configs", config_name)
#        ckpt_path = folder_paths.get_full_path_or_raise("checkpoints", ckpt_name)
#        return comfy.sd.load_checkpoint(config_path, ckpt_path, output_vae=True, output_clip=True, embedding_directory=folder_paths.get_folder_paths("embeddings"))

#==============================================================================#
class amCheckpointLoaderSimple:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "ckpt_name": ("STRING", {"tooltip": "The name of the checkpoint (model) to load."}),
            }
        }
    RETURN_TYPES = ("MODEL", "CLIP", "VAE")
    OUTPUT_TOOLTIPS = ("The model used for denoising latents.",
                       "The CLIP model used for encoding text prompts.",
                       "The VAE model used for encoding and decoding images to and from latent space.")
    FUNCTION = "load_checkpoint"

    CATEGORY = "AM/Loaders"
    DESCRIPTION = "Loads a diffusion model checkpoint, diffusion models are used to denoise latents."

    def load_checkpoint(self, ckpt_name):
        ckpt_path = folder_paths.get_full_path_or_raise("checkpoints", ckpt_name)
        out = comfy.sd.load_checkpoint_guess_config(ckpt_path, output_vae=True, output_clip=True, embedding_directory=folder_paths.get_folder_paths("embeddings"))
        return out[:3]


    #@classmethod
    #def INPUT_TYPES(cls):
    #    return {"required": {"ckpt_name": ("STRING",)}}
    #RETURN_TYPES = ("MODEL", "CLIP", "VAE")
    #FUNCTION = "load_checkpoint"
    #CATEGORY = "AM/Loaders"

    #def load_checkpoint(self, ckpt_name):
    #    model_path = folder_paths.get_full_path_or_raise("checkpoints", ckpt_name)
    #    #if model_path is None:
    #    #    raise ValueError(f"Checkpoint '{ckpt_name}' not found.")
    #    model, clip, vae = comfy.sd.load_checkpoint_guess_config(model_path, output_vae=True, output_clip=True, embedding_directory=folder_paths.get_folder_paths("embeddings"))
    #    return (model, clip, vae)



# ChatGPT code
#class amCustomLoadCheckpoint:
#    @classmethod
#    def INPUT_TYPES(cls):
#        return {"required": {"ckpt_name": ("STRING",)}}
#    RETURN_TYPES = ("MODEL",)
#    FUNCTION = "load_checkpoint"
#    CATEGORY = "Loaders"
#    def load_checkpoint(self, ckpt_name):
#        model_path = folder_paths.get_full_path("checkpoints", ckpt_name)
#        if model_path is None:
#            raise ValueError(f"Checkpoint '{ckpt_name}' not found.")
#        return (mm.load_model(model_path),)

#==============================================================================#
class amUNETLoader:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "unet_name": ("STRING",),
                              "weight_dtype": (["default", "fp8_e4m3fn", "fp8_e4m3fn_fast", "fp8_e5m2"],)
            }
        }
    RETURN_TYPES = ("MODEL",)
    FUNCTION = "load_unet"

    CATEGORY = "AM/Loaders"

    def load_unet(self, unet_name, weight_dtype):
        model_options = {}
        if weight_dtype == "fp8_e4m3fn":
            model_options["dtype"] = torch.float8_e4m3fn
        elif weight_dtype == "fp8_e4m3fn_fast":
            model_options["dtype"] = torch.float8_e4m3fn
            model_options["fp8_optimizations"] = True
        elif weight_dtype == "fp8_e5m2":
            model_options["dtype"] = torch.float8_e5m2

        unet_path = folder_paths.get_full_path_or_raise("diffusion_models", unet_name)
        model = comfy.sd.load_diffusion_model(unet_path, model_options=model_options)
        return (model,)

# ChatGPT code
#class amCustomLoadDiffusionModel:
#    @classmethod
#    def INPUT_TYPES(cls):
#        return {"required": {"model_name": ("STRING",)}}
#    RETURN_TYPES = ("MODEL",)
#    FUNCTION = "load_model"
#    CATEGORY = "Loaders"
#    def load_model(self, model_name):
#        model_path = folder_paths.get_full_path("diffusion_models", model_name)
#        if model_path is None:
#            raise ValueError(f"Diffusion model '{model_name}' not found.")
#        return (mm.load_model(model_path),)

#==============================================================================#
class amCustomIndexController:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "trigger": ("BOOLEAN", {"default": False}),  # Advances index when True
                "reset_trigger": ("BOOLEAN", {"default": False}),  # Resets index when True
                "max_index": ("INT", {"default": 10, "min": 1}),  # Max index (for wrap-around)
                "reset_to": ("INT", {"default": 0, "min": 0}),  # Reset value
                "step": ("INT", {"default": 1, "min": 1}),  # Step size
                "wrap_around": ("BOOLEAN", {"default": False}),  # Enable wrap-around
            },
        }
    
    RETURN_TYPES = ("INT",)
    FUNCTION = "update_index"
    CATEGORY = "AM/Control"
    
    def __init__(self):
        self.index = 0  # Internal counter
    
    def update_index(self, trigger, reset_trigger, max_index, reset_to, step, wrap_around):
        if reset_trigger:
            self.index = reset_to  # Reset index
        elif trigger:
            self.index += step  # Increment index
            if wrap_around and self.index >= max_index:
                self.index = reset_to  # Loop back to reset value
        return (self.index,)

#==============================================================================#
class amGetCurrentDateTime:
    time_format = ["%Y%m%d%H%M%S","%Y%m%d%H%M","%Y%m%d","%Y-%m-%d-%H_%M_%S","%Y-%m-%d-%H_%M","%Y-%m-%d","%Y-%m-%d %H-%M-%S","%Y-%m-%d %H-%M","%Y-%m-%d","%H%M","%H%M%S","%H-%M","%H-%M-%S"]
    def __init__(self):
        pass
    
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "style": (s.time_format,),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("time_format",)
    FUNCTION = "get_time"

    CATEGORY = "AM/Text"

    def get_time(self, style):
        now = datetime.now()
        timestamp = now.strftime(style)

        return (timestamp,)

    @classmethod
    def IS_CHANGED(s, style):
        now = datetime.now()
        timestamp = now.strftime(style)
        return (timestamp,)

#==============================================================================#
class amStringMemory:
	@classmethod
	def INPUT_TYPES(cls):
		return {
			"required": {},
			"optional": {
				"input": (
					"STRING",
					{
						"forceInput": True,
					},
				),
			},
		}

	RETURN_TYPES = ("STRING",)
	RETURN_NAMES = ("output",)
	FUNCTION = "remember"
	CATEGORY = "AM/Text"
	OUTPUT_NODE = True

	def __init__(self):
		self.value = ""

	def remember(self, input=None):
		if input is not None:
			self.value = input

		return {
			"ui": {
				"text": [self.value],
			},
			"result": (self.value,),
		}

	def get_extra_state(self):
		return {
			"value": self.value,
		}

	def set_extra_state(self, state):
		if state is not None:
			self.value = state.get("value", "")

#==============================================================================#
class amStripExtension:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "filename": ("STRING", {
                    "default": "",
                }),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("filename",)
    FUNCTION = "strip_extension"
    CATEGORY = "AM/File"

    DISPLAY_NAME = "AM Strip Extension"

    def strip_extension(self, filename):
        filename, _ = os.path.splitext(filename)
        return (filename,)

#==============================================================================#
class AlwaysEqualProxy(str):
    def __eq__(self, _):
        return True

    def __ne__(self, _):
        return False

any_type = AlwaysEqualProxy("*")

#------------------------------------------------------------------------------#
class amLogMessage:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "any": (any_type, {}),  # Accept any type
                "text": ("STRING", {"default": "Passthrough triggered"}),
            },
        }

    RETURN_TYPES = (any_type,)  # Return same type as input
    RETURN_NAMES = ("out",)
    FUNCTION = "log_and_return"
    CATEGORY = "AM/Text"
    OUTPUT_NODE = True

    def log_and_return(self, any, text):
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
        print(f"{timestamp} {text}")
        return (any,)  # Must return a tuple

#==============================================================================#
class amLogFinalPromptWithFilename:
    @staticmethod
    def INPUT_TYPES():
        return {
            "required": {
                "prompt": ("STRING", ),
                "identifier": ("STRING", ),
                "log_enabled": ("BOOLEAN", {"default": True}),  # Log toggle
                "print_enabled": ("BOOLEAN", {"default": True}),  # Print toggle
                "log_dir": ("STRING", {"default": "./logs"}),  # Default log directory
                "log_filename": ("STRING", {"default": "comfyui_prompts.log"})  # Default log filename
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)  # Updated return name
    FUNCTION = "log_prompt"
    CATEGORY = "AM/Text"  # Set the node category
    OUTPUT_NODE = True

    def log_prompt(self, prompt, identifier, log_enabled, print_enabled, log_dir, log_filename):
        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # If logging is enabled, save the prompt to a log file
        if log_enabled:
            # Ensure the directory exists
            if not os.path.exists(log_dir):
                os.makedirs(log_dir)

            # Ensure filename has a valid extension
            if not log_filename.endswith(".log") and not log_filename.endswith(".json"):
                log_filename += ".log"  # Default to .log if no extension

            # Construct full path
            log_file_path = os.path.join(log_dir, log_filename)

            # Format log entry
            log_entry = {
                "timestamp": timestamp,
                "identifier": identifier,
                "prompt": prompt
            }

            # Append log entry to the specified file
            with open(log_file_path, "a", encoding="utf-8") as log_file:
                log_file.write(json.dumps(log_entry, indent=4) + "\n\n")

        # If printing is enabled, print the identifier and prompt to the console
        if print_enabled:
            print(f"[{timestamp}] Identifier: \"{identifier}\" | Prompt: \"{prompt}\"")

        return (prompt,)

#==============================================================================#
class amLogWorkflowConfig:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "identifier": ("STRING", ),
                "full_workflow": ("BOOLEAN", {"default": False}),
                "include_filter": ("STRING", {"default": ".*"}),
                "exclude_filter": ("STRING", {"default": ""}),
                "log_enabled": ("BOOLEAN", {"default": True}),
                "print_enabled": ("BOOLEAN", {"default": True}),
                "log_dir": ("STRING", {"default": folder_paths.get_output_directory()}),
                "log_filename": ("STRING", {"default": "comfyui_workflow.log"})
            },
            "hidden": {
                "extra_pnginfo": "EXTRA_PNGINFO"
            }
        }

    RETURN_TYPES = ()
    FUNCTION = "log_workflow"
    CATEGORY = "AM/Text"
    OUTPUT_NODE = True

    @classmethod
    def IS_CHANGED(cls, **kwargs):
        return float("NaN")

    def log_workflow(self, identifier, full_workflow, include_filter, exclude_filter, log_enabled, print_enabled,
                     log_dir, log_filename, extra_pnginfo=None):

        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Extract workflow
        workflow = (extra_pnginfo or {}).get("workflow", {})

        if full_workflow:
            log_entry = workflow
        else:

            try:
                include_pattern = re.compile(include_filter, re.IGNORECASE)
                exclude_pattern = re.compile(exclude_filter, re.IGNORECASE) if exclude_filter else None

            except re.error as e:
                print(f"[amLogWorkflowConfig] Invalid regexp: {e}")
                return {}

            nodes = []

            for node in workflow.get("nodes", []):

                title = node.get("title") or ""
                node_type = node.get("type") or ""

                # Check inclusion patterns first. If OK check exclusion patter
                if not include_pattern.search(title) and not include_pattern.search(node_type):
                    continue
                elif exclude_pattern.search(title) or exclude_pattern.search(node_type):
                    continue

                widgets = node.get("widgets_values_named")

                # Fall back to positional values if unavailable
                if widgets is None:
                    widget_names = [
                        w.get("name")
                        for w in node.get("widgets", [])
                        if isinstance(w, dict)
                    ]

                    widget_values = node.get("widgets_values", [])

                    widgets = {
                        widget_names[i] if i < len(widget_names) and widget_names[i]
                        else f"widget_{i}": value
                        for i, value in enumerate(widget_values)
                    }

                nodes.append({
                    "id": node.get("id"),
                    "type": node.get("type"),
                    "title": node.get("title"),
                    "widgets": widgets
                })

            # Format log entry
            log_entry = {
                "timestamp": timestamp,
                "identifier": identifier,
                "workflow": nodes
            }

        # Convert to formatted JSON
        json_output = json.dumps(log_entry, indent=4, ensure_ascii=False)

        # If logging is enabled, append to log file
        if log_enabled:
            os.makedirs(log_dir, exist_ok=True)

            # Ensure filename has a valid extension
            if full_workflow:
                if not log_filename.endswith((".json")):
                    log_filename += ".json"
            else:
                if not log_filename.endswith((".log")):
                    log_filename += ".log"

            # Construct full path
            log_file_path = os.path.join(log_dir, log_filename)

            with open(log_file_path, "a", encoding="utf-8") as log_file:
                log_file.write(json_output + "\n\n")

        # If printing is enabled, print to console
        if print_enabled:
            print(f"\n[{timestamp}] Identifier: \"{identifier}\"")
            print(json_output)
            print(f"End Identifier: \"{identifier}\"\n")

        return {}

#==============================================================================#
from collections import OrderedDict
from comfy_execution.graph import ExecutionBlocker

class amModelSwitch2:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 2, "step": 1})
            }),
            "optional": OrderedDict({
                "model_1": ("MODEL",),
                "model_2": ("MODEL",),
                "clip_1": ("CLIP",),
                "clip_2": ("CLIP",)
            })
        })
    
    RETURN_TYPES = ("MODEL", "CLIP")
    FUNCTION = "route_model_and_clip"
    CATEGORY = "AM/Routing"
    
    def route_model_and_clip(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Default to execution blockers to prevent processing
        model = ExecutionBlocker(None)
        clip = ExecutionBlocker(None)
        
        # Only use selected inputs
        if 0 <= selected_index < 2:
            model_key = f"model_{selected_index + 1}"
            clip_key = f"clip_{selected_index + 1}"
            
            model = kwargs.get(model_key, ExecutionBlocker(None))
            clip = kwargs.get(clip_key, ExecutionBlocker(None))
        
        return model, clip

#==============================================================================#
class amModelSwitch3:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 3, "step": 1})
            }),
            "optional": OrderedDict({
                "model_1": ("MODEL",),
                "model_2": ("MODEL",),
                "model_3": ("MODEL",),
                "clip_1": ("CLIP",),
                "clip_2": ("CLIP",),
                "clip_3": ("CLIP",)
            })
        })
    
    RETURN_TYPES = ("MODEL", "CLIP")
    FUNCTION = "route_model_and_clip"
    CATEGORY = "AM/Routing"
    
    def route_model_and_clip(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Default to execution blockers to prevent processing
        model = ExecutionBlocker(None)
        clip = ExecutionBlocker(None)
        
        # Only use selected inputs
        if 0 <= selected_index < 3:
            model_key = f"model_{selected_index + 1}"
            clip_key = f"clip_{selected_index + 1}"
            
            model = kwargs.get(model_key, ExecutionBlocker(None))
            clip = kwargs.get(clip_key, ExecutionBlocker(None))
        
        return model, clip

#==============================================================================#
class amLatentSwitch2:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 2, "step": 1})
            }),
            "optional": OrderedDict({
                "latent_1": ("LATENT",),
                "latent_2": ("LATENT",)
            })
        })
    
    RETURN_TYPES = ("LATENT",)
    FUNCTION = "route_latent"
    CATEGORY = "AM/Routing"
    
    def route_latent(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Default to execution blockers to prevent processing
        latent = ExecutionBlocker(None)
        
        # Only use selected inputs
        if 0 <= selected_index < 2:
            latent_key = f"latent_{selected_index + 1}"
            
            latent = kwargs.get(latent_key, ExecutionBlocker(None))
        
        return (latent,)

#==============================================================================#
class amLatentSwitch3:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 3, "step": 1})
            }),
            "optional": OrderedDict({
                "latent_1": ("LATENT",),
                "latent_2": ("LATENT",),
                "latent_3": ("LATENT",)
            })
        })
    
    RETURN_TYPES = ("LATENT",)
    FUNCTION = "route_latent"
    CATEGORY = "AM/Routing"
    
    def route_latent(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Default to execution blockers to prevent processing
        latent = ExecutionBlocker(None)
        
        # Only use selected inputs
        if 0 <= selected_index < 3:
            latent_key = f"latent_{selected_index + 1}"
            
            latent = kwargs.get(latent_key, ExecutionBlocker(None))
        
        return (latent,)

#==============================================================================#
class amImageInputSwitch4:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 4, "step": 1})
            }),
            "optional": OrderedDict({
                "image_1": ("IMAGE",),
                "image_2": ("IMAGE",),
                "image_3": ("IMAGE",),
                "image_4": ("IMAGE",)
            })
        })
    
    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "route_image"
    CATEGORY = "AM/Routing"
    
    def route_image(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Default to execution blockers to prevent processing
        image = ExecutionBlocker(None)
        
        # Only use selected inputs
        if 0 <= selected_index < 4:
            image_key = f"image_{selected_index + 1}"
            
            image = kwargs.get(image_key, ExecutionBlocker(None))
        
        return (image,)

#==============================================================================#
class amConditioningSwitch2:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 2, "step": 1})
            }),
            "optional": OrderedDict({
                "pos_1": ("CONDITIONING",),
                "pos_2": ("CONDITIONING",),
                "neg_1": ("CONDITIONING",),
                "neg_2": ("CONDITIONING",)
            })
        })
    
    RETURN_TYPES = ("CONDITIONING", "CONDITIONING")
    RETURN_NAMES = ("+ve", "-ve")
    FUNCTION = "route_conditioning"
    CATEGORY = "AM/Routing"
    
    def route_conditioning(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Ensure the selected index is within range
        pcond = ExecutionBlocker(None)
        ncond = ExecutionBlocker(None)
        
        if 0 <= selected_index < 2:
            pcond_key = f"pos_{selected_index + 1}"
            ncond_key = f"neg_{selected_index + 1}"
            
            pcond = kwargs.get(pcond_key, ExecutionBlocker(None))
            ncond = kwargs.get(ncond_key, ExecutionBlocker(None))
        
        return pcond, ncond

#==============================================================================#
class amConditioningSwitch3:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "index": ("INT", {"default": 1, "min": 1, "max": 3, "step": 1})
            }),
            "optional": OrderedDict({
                "pos_1": ("CONDITIONING",),
                "pos_2": ("CONDITIONING",),
                "pos_3": ("CONDITIONING",),
                "neg_1": ("CONDITIONING",),
                "neg_2": ("CONDITIONING",),
                "neg_3": ("CONDITIONING",)
            })
        })
    
    RETURN_TYPES = ("CONDITIONING", "CONDITIONING")
    RETURN_NAMES = ("+ve", "-ve")
    FUNCTION = "route_conditioning"
    CATEGORY = "AM/Routing"
    
    def route_conditioning(self, index, **kwargs):
        # Adjust index to 0-based
        selected_index = index - 1
        
        # Ensure the selected index is within range
        pcond = ExecutionBlocker(None)
        ncond = ExecutionBlocker(None)
        
        if 0 <= selected_index < 3:
            pcond_key = f"pos_{selected_index + 1}"
            ncond_key = f"neg_{selected_index + 1}"
            
            pcond = kwargs.get(pcond_key, ExecutionBlocker(None))
            ncond = kwargs.get(ncond_key, ExecutionBlocker(None))
        
        return pcond, ncond

#==============================================================================#
class amImageOutputSwitch:
    @classmethod
    def INPUT_TYPES(cls):
        return OrderedDict({
            "required": OrderedDict({
                "input": ("IMAGE",),
                "index": ("INT", {"default": 0, "min": 0, "max": 2, "step": 1})
            })
        })
    
    RETURN_TYPES = ("IMAGE", "IMAGE", "IMAGE")
    RETURN_NAMES = ("0: Off", "1: -W/F", "2: +W/F")
    FUNCTION = "route_image"
    CATEGORY = "AM/Routing"
    
    def route_image(self, input, index):
        # Adjust index to 0-based
        #selected_index = index - 1
        selected_index = index
        
        # Route the image to the selected output
        outputs = [ExecutionBlocker(None), ExecutionBlocker(None), ExecutionBlocker(None)]
        if 0 <= selected_index < 3:
            outputs[selected_index] = input
        
        return tuple(outputs)

#==============================================================================#
class amStringReplace:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "input": ("STRING", ),
                "lookup": ("STRING", {"multiline": True, "default": "\"key1\": \"value1\"\n\"key2\": \"value2\""}),
                "lookup_table_file": ("STRING", {"default": "", "multiline": False}),
            }
        }

    RETURN_TYPES = ("STRING",)
    FUNCTION = "process_string"
    CATEGORY = "AM/Text"

    def load_lookup_table(self, lookup: str, lookup_table_file: str) -> Dict[str, str]:
        lookup_dict = {}

        #print(f"Raw lookup:\n{lookup}")
        #print(f"Lookup table file: {lookup_table_file}")
        
        # Parse text input ("key": "value" format)
        if lookup.strip():
            try:
                lookup_dict = json.loads("{" + lookup.strip().replace("\n", ",") + "}")
            except json.JSONDecodeError as e:
                print(f"Error parsing text input: {e}")
                return {}
         
        # Try loading from file if provided
        if lookup_table_file and os.path.exists(lookup_table_file):
            try:
                with open(lookup_table_file, "r", encoding="utf-8") as file:
                    lookup_dict = json.load(file)
            except (json.JSONDecodeError, OSError) as e:
                print(f"Error reading lookup table file: {e}")
                return {}
        
        #print(f"Parsed lookup_dict: {lookup_dict}")
        return lookup_dict

    def process_string(self, input: str, lookup: str, lookup_table_file: str):
        lookup_dict = self.load_lookup_table(lookup, lookup_table_file)
        
        if not lookup_dict:
            #print("No valid lookup dictionary found. Returning original string.")
            return (input,)
        
        for key, value in lookup_dict.items():
            input = input.replace(key, value)
        
        #print(f"Processed output_string:\n{input}")
        return (input,)

#==============================================================================#
class amBoundedNumber:
    def __init__(self):
        self.value = 0
        self.min_value = 0
        self.max_value = 100
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "min_value": ("FLOAT", {"label": "min", "default": 0.0, "min": -1e10, "max": 1e10, "step": 0.1}),
                "max_value": ("FLOAT", {"label": "max", "default": 100.0, "min": -1e10, "max": 1e10, "step": 0.1}),
                "value": ("FLOAT", {"default": 50.0, "min": -1e10, "max": 1e10, "step": 0.1}),
#                "value": ("FLOAT", {"default": 50.0, "min": 0.0, "max": 100.0, "step": 0.1}),
#                "value": ("FLOAT", {"default": 50.0, "min": lambda d: d["min_value"], "max": lambda d: d["max_value"], "step": 0.1}),
            }
        }
    
    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "clamp_value"
    CATEGORY = "AM/Control"
    
    def clamp_value(self, min_value, max_value, value):
        clamped_value = max(min_value, min(max_value, value))
        self.value = clamped_value
        return (float(clamped_value),)

#==============================================================================#
class amBoundedInteger:
    def __init__(self):
        self.value = 0
        self.min_value = 0
        self.max_value = 100
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "min_value": ("INT", {"label": "min", "default": 0, "min": -2147483648, "max": 2147483647, "step": 1}),
                "max_value": ("INT", {"label": "max", "default": 100, "min": -2147483648, "max": 2147483647, "step": 1}),
                "value": ("INT", {"default": 50, "min": -2147483648, "max": 2147483647, "step": 1}),
#                "value": ("INT", {"default": 50, "min": 0, "max": 100, "step": 1}),
#                "value": ("INT", {"default": 50, "min": lambda d: d["min_value"], "max": lambda d: d["max_value"], "step": 1}),
            }
        }
    
    RETURN_TYPES = ("INT",)
    FUNCTION = "clamp_value"
    CATEGORY = "AM/Control"
    
    def clamp_value(self, min_value, max_value, value):
        clamped_value = max(min_value, min(max_value, value))
        self.value = clamped_value
        return (clamped_value,)

#==============================================================================#
NODE_CLASS_MAPPINGS = {
    "amLoadCheckpoint": amCheckpointLoaderSimple,
    "amLoadDiffusionModel": amUNETLoader,
    "amCustomIndexController": amCustomIndexController,
    "amGetCurrentDateTime": amGetCurrentDateTime,
    "amStringMemory": amStringMemory,
    "amStripExtension": amStripExtension,
    "amLogMessage": amLogMessage,
    "amLogFinalPromptWithFilename": amLogFinalPromptWithFilename,
    "amLogWorkflowConfig": amLogWorkflowConfig,
    "amModelSwitch2": amModelSwitch2,
    "amModelSwitch3": amModelSwitch3,
    "amLatentSwitch2": amLatentSwitch2,
    "amLatentSwitch3": amLatentSwitch3,
    "amConditioningSwitch2": amConditioningSwitch2,
    "amConditioningSwitch3": amConditioningSwitch3,
    "amImageSwitch": amImageOutputSwitch,
    "amImageInputSwitch4": amImageInputSwitch4,
    "amStringReplace": amStringReplace,
    "amBoundedNumber": amBoundedNumber,
    "amBoundedInteger": amBoundedInteger,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "amLoadCheckpoint": "AM Load Checkpoint",
    "amLoadDiffusionModel": "AM Load Diffusion Model",
    "amCustomIndexController": "AM Custom Index Controller",
    "amGetCurrentDateTime": "AM Current Date & Time",
    "amStringMemory": "AM String Memory",
    "amStripExtension": "AM Strip Extension",
    "amLogMessage": "AM Log Message",
    "amLogFinalPromptWithFilename": "AM Log Final Prompt with Filename",
    "amLogWorkflowConfig": "AM Log Workflow Config",
    "amModelSwitch2": "AM 2 way Model Switch",
    "amModelSwitch3": "AM 3 way Model Switch",
    "amLatentSwitch2": "AM 2 way Latent Switch",
    "amLatentSwitch3": "AM 3 way Latent Switch",
    "amConditioningSwitch2": "AM 2 way Conditioning Switch",
    "amConditioningSwitch3": "AM 3 way Conditioning Switch",
    "amImageSwitch": "AM Image Output Switch",
    "amImageInputSwitch4": "AM 4-way Image Input Switch",
    "amStringReplace": "AM String Replace",
    "amBoundedNumber": "AM Bounded Number Node",
    "amBoundedInteger": "AM Bounded Integer Node",
}

#==============================================================================#
# vi: ts=4 sw=4 expandtab
