#include <iostream>
#include <fstream>
#include <vector>
#include <sstream>
#include <algorithm>

std::vector<std::string> splitString(const std::string& s, char delimiter) {
    std::vector<std::string> tokens;
    std::istringstream tokenStream(s);
    std::string token;
    while (std::getline(tokenStream, token, delimiter)) {
        tokens.push_back(token);
    }
    return tokens;
}

std::vector<std::string> findMatchingLanguages(const std::vector<std::string>& languages, const std::string& input) {
    std::vector<std::string> inputLanguages = splitString(input, ',');
    std::vector<std::string> matchingLanguages;

    for (const auto& inputLang : inputLanguages) {
        size_t maxLength = 0;
        for (const auto& lang : languages) {
            size_t pos = inputLang.find(lang);
            if (pos != std::string::npos && lang.length() > maxLength) {
                maxLength = lang.length();
                matchingLanguages.push_back(lang);
            }
        }
    }

    return matchingLanguages;
}

int main() {
    // Read languages from file
    std::ifstream inputFile("C:/Users/leonc/College/Lang-names-o.txt");
    if (!inputFile.is_open()) {
        std::cerr << "Error opening file." << std::endl;
        return 1;
    }

    std::string line;
    std::vector<std::string> languages;

    while (std::getline(inputFile, line)) {
        languages.push_back(line);
    }

    inputFile.close();

    // Take user input
    std::string userInput;
    std::cout << "Enter language input: ";
    std::getline(std::cin, userInput);

    // Find matching languages
    std::vector<std::string> results = findMatchingLanguages(languages, userInput);

    if (!results.empty()) {
        std::cout << "Output: ";
        for (size_t i = 0; i < results.size(); ++i) {
            std::cout << results[i];
            if (i < results.size() - 1) {
                std::cout << ", ";
            }
        }
        std::cout << std::endl;
    }
    else {
        std::cout << "No matching languages found." << std::endl;
    }

    // Process string containing language information
    std::string inputString = "Old Frisian fader , feder (West Frisian faar ), Old Dutch fadar , fader (Middle Dutch vāder , Dutch vader )";
    std::istringstream iss(inputString);

    std::string token;
    while (std::getline(iss, token, '(')) {
        std::cout << "Outside brackets: " << token << std::endl;
        if (std::getline(iss, token, ')')) {
            std::cout << "Inside brackets: " << token << std::endl;
        }
    }

    return 0;
}



//Got the two codes joined but they are like two seperate codes i need to be able to join them so i have to chnage things 
//15/02/24