#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <regex>

// Function to trim leading and trailing whitespaces
std::string trim(const std::string& str) {
    size_t first = str.find_first_not_of(' ');
    size_t last = str.find_last_not_of(' ');
    return str.substr(first, (last - first + 1));
}

// ANSI escape codes for text color
#define RESET   "\033[0m"
#define RED     "\033[31m"
#define BLUE    "\033[34m"

int main() {
    // Read language names from file
    std::ifstream langFile("C:/Users/leonc/College/Lang-names-o.txt");
    if (!langFile.is_open()) {
        std::cerr << "Error opening language file." << std::endl;
        return 1;
    }

    std::vector<std::string> languages;
    std::string line;
    while (std::getline(langFile, line)) {
        languages.push_back(trim(line)); // Trim leading/trailing whitespaces
    }
    langFile.close();

    // Your input text
    std::string input;
    std::cout << "Enter the text: ";
    std::getline(std::cin, input);

    // Convert input and language names to lowercase for case-insensitive comparison
    std::transform(input.begin(), input.end(), input.begin(), ::tolower);

    for (const std::string& language : languages) {
        std::string lowerLanguage = trim(language);
        std::transform(lowerLanguage.begin(), lowerLanguage.end(), lowerLanguage.begin(), ::tolower);

        // Use regex for matching language names in the input
        std::regex langRegex("\\b" + lowerLanguage + "\\b"); // Word boundary to match whole words
        std::smatch match;

        // Check if language is within brackets
        if (std::regex_search(input, match, langRegex)) {
            size_t startPos = input.find(match[0].str());
            size_t endPos = startPos + match[0].length();

            // Check if the language is within brackets
            if (startPos > 0 && input[startPos - 1] == '(' && endPos < input.length() && input[endPos] == ')') {
                input = std::regex_replace(input, langRegex, BLUE + language + RESET);
            }
            else {
                input = std::regex_replace(input, langRegex, RED + language + RESET);
            }
        }
    }

    // Print the modified input
    std::cout << input << std::endl;

    return 0;
}
