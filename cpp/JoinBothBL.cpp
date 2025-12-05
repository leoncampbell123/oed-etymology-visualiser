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

    std::vector<std::string> foundLanguages;  // Vector to store found languages

    for (const std::string& language : languages) {
        std::string lowerLanguage = trim(language);
        std::transform(lowerLanguage.begin(), lowerLanguage.end(), lowerLanguage.begin(), ::tolower);

        // Use regex for matching language names in the input
        std::regex langRegex("\\b" + lowerLanguage + "\\b"); // Word boundary to match whole words

        // Check if language is found in the input
        if (std::regex_search(input, langRegex)) {
            input = std::regex_replace(input, langRegex, RED + language + RESET);
            foundLanguages.push_back(language);
        }
    }

    // Print the modified input
    std::cout << "Modified Input: " << input << std::endl;

    // Print the found languages
    std::cout << "Found Languages:" << std::endl;
    for (const std::string& foundLanguage : foundLanguages) {
        std::cout << RED << foundLanguage << RESET << std::endl;
    }

    return 0;
}
