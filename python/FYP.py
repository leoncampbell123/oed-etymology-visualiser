import re
import folium
from folium import IFrame
from branca.element import MacroElement
import os
import graphviz
import webbrowser


class LanguageNode:
    def __init__(self, language, node_number=None):
        self.language = language
        self.node_number = node_number
        self.children = []
        self.words_after = []
        self.period_start = " "
        self.period_end = " "
        self.parent = None  # Existing attribute for the parent language
        self.grandparent = None  # New attribute for the grandparent language


def split_string(s, delimiter):
    return [token.strip() for token in s.split(delimiter) if token.strip()]


# Define the list of words not to be outputted
exclude_words = ["a", "an", "the", "and", "or", "but", "for", "of", "in", "to", "same", "base"]


def find_matching_languages(languages, input_text, previous_node=None, is_root_level=False):
    matching_languages = []
    last_lang_end_pos = 0  # Track the end position of the last language match
    input_text = input_text.strip()

    # Sort languages by length in descending order to prioritize longer matches first
    languages = sorted(languages, key=len, reverse=True)

    # Use regex to find all occurrences of any language in the input_text
    pattern = r'\b(' + '|'.join(re.escape(lang) for lang in languages) + r')\b'
    for match in re.finditer(pattern, input_text):
        lang_start_pos, lang_end_pos = match.span()
        matching_lang = match.group()

        # Capture everything after the last language match up to the start of the current match
        between_words = input_text[last_lang_end_pos:lang_start_pos].strip()
        if between_words:
            # Check if the word should be excluded
            words = split_string(between_words, ',')
            filtered_words = [word for word in words if word.lower() not in exclude_words]
            if filtered_words:
                # Add filtered_words to the previous node's words_after if there's one
                if previous_node:
                    previous_node.words_after.extend(filtered_words)
                elif matching_languages:
                    matching_languages[-1].words_after.extend(filtered_words)

        # Create a new language node for the current match
        matching_node = LanguageNode(matching_lang)
        matching_languages.append(matching_node)
        last_lang_end_pos = lang_end_pos
        previous_node = matching_node

    # After processing all matches, add any remaining text to the last language node's words_after
    if matching_languages and last_lang_end_pos < len(input_text):
        remaining_text = input_text[last_lang_end_pos:].strip()
        if remaining_text:
            # Check if the word should be excluded
            words = split_string(remaining_text, ',')
            filtered_words = [word for word in words if word.lower() not in exclude_words]
            if filtered_words:
                # Add filtered_words to the last node's words_after
                if previous_node:
                    previous_node.words_after.extend(filtered_words)
                else:
                    matching_languages[-1].words_after.extend(filtered_words)

    # Handle case with no languages found but with text present
    if not matching_languages and input_text:
        # Check if the word should be excluded
        words = split_string(input_text, ',')
        filtered_words = [word for word in words if word.lower() not in exclude_words]
        if filtered_words:
            if previous_node:
                previous_node.words_after.extend(filtered_words)
            else:
                matching_languages.append(LanguageNode(" ", node_number=None))
                matching_languages[-1].words_after.extend(filtered_words)

    return matching_languages


def extract_grandparent(text, starting_phrase="A word inherited from", specific_word=None):
    grandparents = []
    if specific_word is None:
        pattern = re.compile(rf"{re.escape(starting_phrase)}\s+([^\.\n]+)")
    else:
        pattern = re.compile(
            rf"({re.escape(starting_phrase)}\s+([^\.\n]+)|{re.escape(specific_word)}\s+([^\ base \n]+)|Indo-European\s)")
    matches = pattern.finditer(text)
    for match in matches:
        for group in match.groups():
            if group is not None:
                grandparents.append(group.strip())
    return grandparents if grandparents else None


def process_nested_brackets(text, languages, period_data):
    root_nodes = []
    bracket_stack = []
    start_pos = 0
    previous_node = None

    # Initialize with the first grandparent found in the text
    current_grandparent = extract_grandparent(text)  # Assuming this function is defined elsewhere

    for i, char in enumerate(text):
        if char == '(':
            if not bracket_stack:  # This means we are at the root level or outside any nested brackets
                outside_text = text[start_pos:i].strip()
                # Check for "Indo-European" or other grandparent trigger terms in the text
                if "Indo-European" in outside_text:
                    current_grandparent = "Indo-European"  # Change the grandparent
                if "Germanic" in outside_text:
                    current_grandparent = "Germanic"
                if "< Germanic" in outside_text:
                    current_grandparent = "Germanic"
                if "as Old English" in outside_text:
                    current_grandparent = "Old English"
                if outside_text.strip():
                    outside_results = find_matching_languages(languages, outside_text, previous_node=previous_node,
                                                              is_root_level=True)
                    for node in outside_results:
                        node.grandparent = current_grandparent  # Set grandparent for root-level languages
                    root_nodes.extend(outside_results)
                    if outside_results:
                        previous_node = outside_results[-1]

            bracket_stack.append(i)
        elif char == ')':
            if bracket_stack:
                opening_bracket_pos = bracket_stack.pop()
                inside_text = text[opening_bracket_pos + 1:i].strip()
                inside_results = find_matching_languages(languages, inside_text, previous_node=previous_node)
                if inside_results:
                    if previous_node:
                        previous_node.children.extend(inside_results)
                        for node in inside_results:
                            # Parent-Child relationship logic with period data
                            for parent in inside_results:
                                if node is not parent and (node.language, parent.language) in period_data:
                                    node.parent = parent.language
                                    node.period_start, node.period_end = period_data[(node.language, parent.language)]
                                    break
                            else:
                                node.parent = previous_node.language if previous_node else None
                                if previous_node and (node.language, previous_node.language) in period_data:
                                    node.period_start, node.period_end = period_data[
                                        (node.language, previous_node.language)]
                                else:
                                    node.period_start, node.period_end = " ", "Undefined"
                    else:
                        root_nodes.extend(inside_results)
                        previous_node = inside_results[-1]

                start_pos = i + 1
            else:
                print("Error: Unmatched closing bracket at position", i)

    # Process text after the last closing bracket
    if start_pos < len(text):
        outside_text = text[start_pos:].strip()
        if "Indo-European" in outside_text:
            current_grandparent = ["Indo-European"]
        if outside_text.strip():
            outside_results = find_matching_languages(languages, outside_text, previous_node=previous_node,
                                                      is_root_level=True)
            for node in outside_results:
                node.grandparent = current_grandparent  # Set grandparent for languages after the last closing bracket
            root_nodes.extend(outside_results)

    return root_nodes


def load_period_data(filepath):
    period_data = {}
    with open(filepath, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().strip('"').split('", "')
            if len(parts) == 3:
                child, parent, range_str = parts
                range_list = eval(range_str)
                period_data[(parent, child)] = range_list
    return period_data


def print_tree(node, level=0, prefix='', last=True):
    if node:
        # ANSI escape codes for colors
        red_start = "\033[91m"  # Red for language
        green_start = "\033[92m"  # Green for period
        blue_start = "\033[94m"  # Blue for grandparent
        magenta_start = "\033[95m"  # Magenta for words_after (used as pink)
        color_end = "\033[0m"  # Reset to default color

        # Conditionally build info strings with colors
        grandparent_info = f"{blue_start}, Grandparent: {node.grandparent}{color_end}" if node.grandparent else ""
        period_info = f"{green_start}, Period: {node.period_start}-{node.period_end}{color_end}" if node.period_start and node.period_end else ""

        # Print node information with color coding
        print(''.join([
            prefix, '└─ ',
            f"{red_start}{node.language}{color_end}, {magenta_start}{node.words_after}{color_end}{period_info}{grandparent_info}"
        ]))

        # Update prefix for child nodes
        prefix += '    ' if last else '│   '
        child_count = len(node.children)

        # Recursive call for each child
        for i, child in enumerate(node.children):
            last_child = i == child_count - 1
            print_tree(child, level + 1, prefix, last_child)


def print_tree_dot(node, file, period_data):
    if node:
        # period_label = f'Period: {node.period_start}-{node.period_end}'
        grandparent_label = f", Grandparent: {node.grandparent}" if node.grandparent else ""
        node_label = f"{node.language}\\n{', '.join(node.words_after)}\\n"
        file.write(f'"{node.language}" [label="{node_label}"];\n')

        if node.parent:
            key = (node.parent, node.language)
            if key in period_data:
                start, end = period_data[key]
                range_label = f' [label="    {start}-{end}    "]'
                file.write(f'"{node.parent}" -> "{node.language}"{range_label};\n')
            else:
                child_period_label = f'< ¬¬  [{node.period_start}-{node.period_end}]      '  # Increased spacing
                file.write(f'"{node.parent}" -> "{node.language}" [label="{child_period_label}"];\n')
        # Optionally, visualize the grandparent relationship
        if node.grandparent:
            # Draw a dashed line from grandparent to this node
            file.write(f'"{node.grandparent}" -> "{node.language}";\n')

        for child in node.children:
            print_tree_dot(child, file, period_data)


def load_language_coords(filepath):
    language_coords = {}
    with open(filepath, encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(':')
            if len(parts) == 2:
                language = parts[0].strip().strip('"')
                coords_str = parts[1].strip().strip('(),')
                coords = tuple(map(float, coords_str.split(',')))
                language_coords[language] = coords
    return language_coords


import folium


def main():
    try:
        with open("C:/Users/leonc/College/Lang-names-o.txt", encoding="utf-8") as input_file:
            languages = [line.strip() for line in input_file]

        period_data = load_period_data("C:/Users/leonc/College/language_periods.txt")
        language_coords = load_language_coords("C:/Users/leonc/College/language_coords.txt")

        user_input = input("Enter raw text: ")
        # Extract the first word from the user input
        first_word = user_input.split()[0] if user_input else "No Input"

        roots = process_nested_brackets(user_input, languages, period_data)

        m = folium.Map(location=[0, 0], zoom_start=2)
        for root in roots:
            if root.language in language_coords:
                coords = language_coords[root.language]
                folium.Marker(coords, popup=root.language, icon=folium.Icon(color='red')).add_to(m)
            for node in root.children:
                if node.language in language_coords:
                    coords = language_coords[node.language]
                    folium.Marker(coords, popup=node.language, icon=folium.Icon(color='blue')).add_to(m)
        map_path = 'language_map.html'
        m.save(map_path)
        webbrowser.open_new_tab(map_path)  # Open the map in a new browser tab

        # Open the DOT file to write the tree structure
        with open("tree_structure.dot", "w", encoding="utf-8") as f:
            f.write("digraph TreeStructure {\n")
            # Add the first word as a standalone node
            f.write(f'"{first_word}" [shape=box];\n')
            for root in roots:
                print_tree_dot(root, f, period_data)
            f.write("}\n")
        graph = graphviz.Source.from_file("tree_structure.dot")
        graph.view()

        # Print the tree structure
        for root in roots:
            print_tree(root)

        # Identify languages with shared words
        words_after_dict = {}
        for root in roots:
            for word in root.words_after:
                words_after_dict.setdefault(word, set()).add(root.language)
            for node in root.children:
                for word in node.words_after:
                    words_after_dict.setdefault(word, set()).add(node.language)

        print("\nLanguages with shared words after them:")
        for word, languages in words_after_dict.items():
            if len(languages) > 1:
                print(f"Word: '{word}' -> Languages: {', '.join(languages)}")

        # Identify languages with at least one common word after them
        shared_words_languages = {}
        for word, languages in words_after_dict.items():
            for language in languages:
                shared_words_languages.setdefault(language, set()).add(word)


    except Exception as e:
        print(f"Error: {e}")
        return 1

    return 0


if __name__ == "__main__":
    main()