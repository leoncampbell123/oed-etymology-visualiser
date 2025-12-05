//C:/Users/leonc/College/Lang-names-o.txt

#include <iostream>
#include <fstream>
#include <sstream>
#include <algorithm>
#include <string>
#include <vector>

// Function to remove formatting tags
std::string removeFormatting(const std::string& input) {
    std::string result;
    bool insideFormatting = false;

    for (char c : input) {
        if (c == '*' && !insideFormatting) {
            insideFormatting = true;
        }
        else if (c == '*' && insideFormatting) {
            insideFormatting = false;
        }
        else if (!insideFormatting) {
            result += c;
        }
    }

    return result;
}

int main() {
    // Open the text file
    std::ifstream langFile("C:/Users/leonc/College/Lang-names-o.txt");

    // Check if the file is open successfully
    if (!langFile.is_open()) {
        std::cerr << "Error opening file." << std::endl;
        return 1;
    }

    // Store the languages in a vector
    std::vector<std::string> languages;
    std::string lang;

    // Read each line from the file and store it in the vector
    while (std::getline(langFile, lang)) {
        languages.push_back(lang);
    }

    // Close the file
    langFile.close();

    // Prompt the user to enter text
    std::cout << "Enter your text: ";
    std::string text;
    std::getline(std::cin, text);

    // Iterate through each language and format it in the text
    for (const auto& language : languages) {
        // Remove formatting tags and find occurrences of the language in the text
        std::string formattedLanguage = removeFormatting(language);
        size_t pos = text.find(formattedLanguage);

        // Format the entire phrase if found
        while (pos != std::string::npos) {
            // Add formatting (you can customize this part)
            text.insert(pos, "**");
            text.insert(pos + formattedLanguage.length() + 2, "**");
            // Find the next occurrence
            pos = text.find(formattedLanguage, pos + 4);
        }
    }

    // Print the modified text
    std::cout << "Modified text:\n" << text << std::endl;

    return 0;
}

