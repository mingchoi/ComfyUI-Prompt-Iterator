"""
ComfyUI Prompt Iterator Custom Nodes

This module provides two custom nodes for iterating through prompts and templates:
1. PromptIteratorNode - Iterates through multi-line prompts
2. PromptTemplateIteratorNode - Iterates through keywords and fills templates
"""

# Global counter shared between all iterator nodes
_iteration_counter = 0


def get_counter():
    """Get the current iteration counter value."""
    global _iteration_counter
    return _iteration_counter


def increment_counter():
    """Increment the global iteration counter."""
    global _iteration_counter
    _iteration_counter += 1
    return _iteration_counter


def reset_counter():
    """Reset the global iteration counter to 0."""
    global _iteration_counter
    _iteration_counter = 0
    return _iteration_counter


class PromptIteratorNode:
    """
    A node that iterates through multi-line prompts, outputting one line per execution.
    Uses a global counter to track the current position.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "prompts": ("STRING", {
                    "multiline": True,
                    "default": "prompt 1\nprompt 2\nprompt 3"
                }),
            },
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("prompt",)
    FUNCTION = "iterate"
    CATEGORY = "utils"
    OUTPUT_NODE = False
    
    @classmethod
    def IS_CHANGED(cls, prompts):
        """Force execution on every run by returning the current counter."""
        return get_counter()
    
    def iterate(self, prompts):
        """
        Iterate through prompts and return the current one based on global counter.
        
        Args:
            prompts: Multi-line string containing prompts (one per line)
            
        Returns:
            tuple: (current_prompt, ui_dict) where ui_dict contains the current index
        """
        # Split prompts by newlines and filter out empty lines
        prompt_lines = [line.strip() for line in prompts.split('\n') if line.strip()]
        
        if not prompt_lines:
            return ("",)
        
        # Get current counter value
        counter = get_counter()
        
        # Calculate current index with wraparound
        current_index = counter % len(prompt_lines)
        current_prompt = prompt_lines[current_index]
        
        # Increment counter for next execution
        increment_counter()
        
        # Return the prompt and UI info
        return {
            "ui": {
                "text": [f"Index: {current_index} / {len(prompt_lines) - 1}"]
            },
            "result": (current_prompt,)
        }


class PromptTemplateIteratorNode:
    """
    A node that iterates through keywords and fills a template string.
    Uses the same global counter as PromptIteratorNode.
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "keywords": ("STRING", {
                    "multiline": True,
                    "default": "cat\ndog\nbird"
                }),
                "template": ("STRING", {
                    "multiline": False,
                    "default": "A photo of a {keyword}"
                }),
            },
        }
    
    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("output",)
    FUNCTION = "iterate"
    CATEGORY = "utils"
    OUTPUT_NODE = False
    
    @classmethod
    def IS_CHANGED(cls, keywords, template):
        """Force execution on every run by returning the current counter."""
        return get_counter()
    
    def iterate(self, keywords, template):
        """
        Iterate through keywords and fill the template with the current keyword.
        
        Args:
            keywords: Multi-line string containing keywords (one per line)
            template: Template string with {keyword} placeholder
            
        Returns:
            tuple: (filled_template, ui_dict) where ui_dict contains the current index
        """
        # Split keywords by newlines and filter out empty lines
        keyword_lines = [line.strip() for line in keywords.split('\n') if line.strip()]
        
        if not keyword_lines:
            return ("",)
        
        # Get current counter value
        counter = get_counter()
        
        # Calculate current index with wraparound
        current_index = counter % len(keyword_lines)
        current_keyword = keyword_lines[current_index]
        
        # Fill template with current keyword
        output = template.replace("{keyword}", current_keyword)
        
        # Increment counter for next execution
        increment_counter()
        
        # Return the filled template and UI info
        return {
            "ui": {
                "text": [f"Index: {current_index} / {len(keyword_lines) - 1}"]
            },
            "result": (output,)
        }


# Node class mappings for ComfyUI
NODE_CLASS_MAPPINGS = {
    "PromptIterator": PromptIteratorNode,
    "PromptTemplateIterator": PromptTemplateIteratorNode,
}

# Display name mappings for ComfyUI UI
NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptIterator": "Prompt Iterator",
    "PromptTemplateIterator": "Prompt Template Iterator",
}
