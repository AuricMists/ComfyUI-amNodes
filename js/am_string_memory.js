import { app } from "../../scripts/app.js";
import { ComfyWidgets } from "../../scripts/widgets.js";

app.registerExtension({
	name: "AM.StringMemory",

	async beforeRegisterNodeDef(nodeType, nodeData, app) {

		if (nodeData.name !== "amStringMemory") {
			return;
		}

		const onExecuted = nodeType.prototype.onExecuted;

		nodeType.prototype.onExecuted = function(message) {

			onExecuted?.apply(this, arguments);

			if (!message?.text) {
				return;
			}

			// Find the existing display widget.
			let textWidget = this.widgets?.find(
				w => w.name === "displaytext"
			);

			// Create it if it doesn't already exist.
			if (!textWidget) {

				textWidget = ComfyWidgets.STRING(
					this,
					"displaytext",
					["STRING", { multiline: true }],
					app
				).widget;

				// Make the display read-only.
				textWidget.inputEl.readOnly = true;

				// Remove the normal input-box appearance.
				textWidget.inputEl.style.border = "none";
				textWidget.inputEl.style.backgroundColor = "transparent";
			}

			// Update the displayed text.
			textWidget.value = message.text.join("");

			this.setSize(this.computeSize());
			this.setDirtyCanvas(true, true);
		};
	},
});

// vi: ts=4 sw=4 noexpandtab foldmethod=marker
