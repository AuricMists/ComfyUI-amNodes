Some useful nodes for ComfyUI

"amCheckpointLoaderSimple":     "AM Load Checkpoint",

	experimental loader under dedvelopment

"amUNETLoader":                 "AM Load Diffusion Model",
	
	experimental loader under dedvelopment

"amCustomIndexController":      "AM Custom Index Controller",
	
	experimental controller under dedvelopment

"amGetCurrentDateTime":         "AM Current Date & Time",
	
	Filename generation helper

"amStringMemory":               "AM String Memory",
	
	Under development

"amStripExtension":             "AM Strip Extension",
	
	Strips the filename extension off a filename.

"amLogMessage":                 "AM Log Message",
	
	Log a message to the console/log file.

"amLogFinalPromptWithFilename": "AM Log Final Prompt with Filename",
	
	Log a prompt and filename to the console/log file.

### Log Workflow Config node

The node produces JSON output to a file and/or the console.<br>
Widget values are:

**identifier:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Some string to identify the workflow configuration - I use the filename of the resultant video.<br>
**full_workflow:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; If true - bypass all filtering and produce the whole workflow as a JSON struct.<br>
**include/exclude_filter:**&nbsp;&nbsp; These filters will include all nodes with a type or title matching 'include_filter' then exclude from this result, any matching 'exclude_filter'.<br>
**Include:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; regexp of nodes to included in the output<br>
**Exclude:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; regexp of nodes to exclude from the output<br>
**log_enabled:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Output the result to the specified log file (.log extension unless full_workflow=true, then .json)<br>
**print_enabled:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Output the result to stdout (console).<br>
**log_dir:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Defaults to currently defined output dir.<br>
**log_filename:**&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; I use the filename of the resultant video.<br>


"amModelSwitch2":               "AM 2 way Model Switch",
	
	Switch routing between 2 models.

"amModelSwitch3":               "AM 3 way Model Switch",
	
	Switch routing between 3 models.

"amLatentSwitch2":              "AM 2 way Latent Switch",
	
	Switch routing between 2 latent images.

"amLatentSwitch3":              "AM 3 way Latent Switch",
	
	Switch routing between 3 latent images.

"amImageInputSwitch4":          "AM 4-way Image Input Switch",
	
	Switch routing between 4 images.

"amConditioningSwitch2":        "AM 2 way Conditioning Switch",
	
	Switch routing between 2 conditionings.

"amConditioningSwitch3":        "AM 3 way Conditioning Switch",
	
	Switch routing between 2 conditionings.

"amImageOutputSwitch":          "AM 3-way Image Output Switch",
	
	Switch image to 3 routes.

"amStringReplace":              "AM String Replace",
	
	Filename generation

"amBoundedNumber":              "AM Bounded Number Node",
	
	Maths - restrict a float to between a min and max value.

"amBoundedInteger":             "AM Bounded Integer Node",

	Maths - restrict an integer to between a min and max value.

vi: sw=4 ts=4 noexpandtab foldmethod=marker
