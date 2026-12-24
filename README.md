# AM Custom Nodes for ComfyUI

This extension adds loader, text, file, routing, and numeric utility nodes to ComfyUI.

## Installation

Clone or copy this repository into ComfyUI's `custom_nodes` directory:

```bash
cd /path/to/ComfyUI/custom_nodes
git clone https://github.com/AuricMists/ComfyUI-amNodes.git
```

Restart ComfyUI after installing or updating the nodes. The extension registers its
nodes from `AM_custom_nodes.py` and the browser extension from `js/am_string_memory.js`.

## Nodes

Use the node identifiers shown below in workflows and API payloads. Display names
are the names shown in the ComfyUI node menu.

| Node identifier | Display name | Purpose |
| --- | --- | --- |
| `amLoadCheckpoint` | AM Load Checkpoint | Experimental: Load a checkpoint as MODEL, CLIP, and VAE outputs |
| `amLoadDiffusionModel` | AM Load Diffusion Model | Experimental: Load a diffusion model with an optional fp8 weight dtype |
| `amCustomIndexController` | AM Custom Index Controller | Experimental: Increment, reset, step, and optionally wrap an integer index |
| `amGetCurrentDateTime` | AM Current Date & Time | Generate a timestamp in a selected format |
| `amStringMemory` | AM String Memory | Experimental: Remember and return a string between executions |
| `amStripExtension` | AM Strip Extension | Remove a filename extension |
| `amLogMessage` | AM Log Message | Print text with a timestamp and pass an arbitrary value through |
| `amLogFinalPromptWithFilename` | AM Log Final Prompt with Filename | Print or append a prompt and identifier to a log file |
| `amLogWorkflowConfig` | AM Log Workflow Config | Print or append workflow JSON |
| `amModelSwitch2` | AM 2 way Model Switch | Route one of two MODEL/CLIP pairs |
| `amModelSwitch3` | AM 3 way Model Switch | Route one of three MODEL/CLIP pairs |
| `amLatentSwitch2` | AM 2 way Latent Switch | Route one of two latent inputs |
| `amLatentSwitch3` | AM 3 way Latent Switch | Route one of three latent inputs |
| `amImageInputSwitch4` | AM 4-way Image Input Switch | Route one of four image inputs |
| `amConditioningSwitch2` | AM 2 way Conditioning Switch | Route positive and negative conditioning pairs |
| `amConditioningSwitch3` | AM 3 way Conditioning Switch | Route positive and negative conditioning pairs |
| `amImageSwitch` | AM Image Output Switch | Route an image to one of three outputs |
| `amStringReplace` | AM String Replace | Replace keys in a string using inline JSON or a JSON lookup file |
| `amBoundedNumber` | AM Bounded Number Node | Clamp a floating-point value to a minimum and maximum |
| `amBoundedInteger` | AM Bounded Integer Node | Clamp an integer value to a minimum and maximum |

### Logging nodes

`amLogMessage` prints a timestamp followed by the message text to the console.
Useful for marking events triggered in your workflow.

`amLogFinalPromptWithFilename` writes a timestamp then an identifier (typically
the filename) and the prompt to the log file when `log_enabled` is true and/or
prints it when `print_enabled` is true. The default directory is `./logs` and the
default filename is `comfyui_prompts.log`; a missing extension is added as `.log`.

`amLogWorkflowConfig` writes workflow data when `log_enabled` is true and/or
prints it when `print_enabled` is true. By default, `include_filter` is `.*` and
`exclude_filter` is empty, so it includes every node whose title or type matches
the include expression. The default log directory is ComfyUI's configured output
directory and the default filename is `comfyui_workflow.log`.

Set `full_workflow` to true to bypass these filters and write the complete
workflow. Full-workflow output receives a `.json` extension automatically when
the configured filename has no `.json` extension; filtered output receives
`.log`.

## Development

The node implementations and mappings are in `AM_custom_nodes.py`.
`__init__.py` exports `NODE_CLASS_MAPPINGS` and declares `WEB_DIRECTORY` for the
`js/` browser extension. Add or rename a node consistently in both the class
mapping and display-name mapping, and restart ComfyUI before testing it.

Any undocumented or experimental nodes are likely to be removed in the future.
