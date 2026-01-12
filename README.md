# ComfyUI Prompt Iterator

A ComfyUI custom node package that provides two nodes for iterating through prompts and templates. Perfect for batch processing, testing multiple prompts, or creating variations.

## Features

- **Prompt Iterator**: Cycle through multiple prompts line by line
- **Prompt Template Iterator**: Fill templates with keywords from a list
- **Global Counter**: Shared counter across all iterator nodes in a session
- **Index Display**: Shows current iteration index in the node UI
- **Auto-wraparound**: Automatically cycles back to the beginning when reaching the end

## Installation

1. Navigate to your ComfyUI custom nodes directory:
   ```bash
   cd ComfyUI/custom_nodes/
   ```

2. Clone or copy this repository:
   ```bash
   git clone https://github.com/yourusername/ComfyUI-prompt-iterator.git
   ```
   
   Or manually copy the `ComfyUI-prompt-iterator` folder into `custom_nodes/`

3. Restart ComfyUI

4. The nodes will appear in the **Utils** category in the node menu

## Nodes

### Prompt Iterator

Iterates through a multi-line list of prompts, outputting one prompt per execution.

**Inputs:**
- `prompts` (STRING, multiline): List of prompts, one per line

**Outputs:**
- `prompt` (STRING): The current prompt

**Example:**
```
Input prompts:
a beautiful sunset
a mountain landscape
a city at night

Execution 1 → "a beautiful sunset"
Execution 2 → "a mountain landscape"
Execution 3 → "a city at night"
Execution 4 → "a beautiful sunset" (wraps around)
```

### Prompt Template Iterator

Iterates through a list of keywords and fills a template string with each keyword.

**Inputs:**
- `keywords` (STRING, multiline): List of keywords, one per line
- `template` (STRING): Template string with `{keyword}` placeholder

**Outputs:**
- `output` (STRING): The filled template

**Example:**
```
Input keywords:
cat
dog
bird

Input template:
A photo of a {keyword} in a garden

Execution 1 → "A photo of a cat in a garden"
Execution 2 → "A photo of a dog in a garden"
Execution 3 → "A photo of a bird in a garden"
Execution 4 → "A photo of a cat in a garden" (wraps around)
```

## Usage

### Basic Workflow

1. Add a **Prompt Iterator** or **Prompt Template Iterator** node to your workflow
2. Enter your prompts or keywords (one per line)
3. Connect the output to your desired node (e.g., CLIP Text Encode)
4. Run the workflow multiple times - each run will use the next prompt/keyword
5. The node displays the current index (e.g., "Index: 2 / 5")

### Shared Counter Behavior

Both nodes share a **global counter** that:
- Increments on each execution
- Persists across workflow runs in the same ComfyUI session
- Resets to 0 when ComfyUI is restarted
- Is shared between all iterator nodes

This means if you use both nodes in the same workflow, they will advance together:
```
Execution 1: Prompt Iterator outputs prompt[0], Template Iterator outputs template with keyword[0]
Execution 2: Prompt Iterator outputs prompt[1], Template Iterator outputs template with keyword[1]
```

### Tips

- **Different list lengths**: If your prompt list has 3 items and keyword list has 5 items, they will cycle independently based on the shared counter
- **Manual reset**: Restart ComfyUI to reset the counter to 0
- **Empty lines**: Empty lines in your input are automatically filtered out
- **Whitespace**: Leading/trailing whitespace is automatically trimmed

## Example Workflows

### Batch Image Generation

```
Prompt Iterator → CLIP Text Encode → KSampler → Save Image
(prompts: different scene descriptions)
```

Run the workflow N times to generate N different images with different prompts.

### Style Variations

```
Prompt Template Iterator → CLIP Text Encode → KSampler → Save Image
(keywords: different styles like "watercolor", "oil painting", "sketch")
(template: "A portrait in {keyword} style")
```

Generate the same subject in different artistic styles.

### Combined Usage

```
Prompt Iterator (subjects) ──┐
                              ├─→ Combine → CLIP Text Encode → ...
Template Iterator (styles) ──┘
```

Create combinations of different subjects and styles.

## Development

### File Structure

```
ComfyUI-prompt-iterator/
├── __init__.py          # Package initialization and node registration
├── nodes.py             # Node implementations
└── README.md            # This file
```

### Global Counter Functions

The `nodes.py` module provides these utility functions:
- `get_counter()`: Get current counter value
- `increment_counter()`: Increment and return new value
- `reset_counter()`: Reset counter to 0 (for advanced usage)

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.
