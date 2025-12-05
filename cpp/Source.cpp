#include <iostream>
#include <vector>
#include <string>

class TreeNode {
public:
    std::string data;
    std::vector<TreeNode*> children;

    TreeNode(const std::string& value) : data(value) {}

    void addChild(TreeNode* child) {
        children.push_back(child);
    }
};

class Tree {
public:
    TreeNode* root;

    Tree(const std::string& rootData) {
        root = new TreeNode(rootData);
    }
};

void printTree(TreeNode* node, int depth, bool isRoot = false) {
    if (node == nullptr) {
        return;
    }

    for (int i = 0; i < depth; ++i) {
        std::cout << "  "; // Two spaces for each level of depth
    }

    std::cout << (isRoot ? "Root-" : "Node-") << node->data << std::endl;

    for (TreeNode* child : node->children) {
        printTree(child, depth + 1);
    }
}

int main() {
    std::string input;
    std::cout << "Enter text: ";
    std::getline(std::cin, input);

    // Assuming the input format is "Root-<text> (Node1-<text1>, Node2-<text2>, ...)"
    size_t pos = input.find(" (");
    std::string rootData = input.substr(0, pos);

    Tree languageTree(rootData);

    // Extracting and adding child nodes
    size_t start = pos + 2; // Start after the opening parenthesis
    size_t end = input.find(")");
    std::string childrenData = input.substr(start, end - start);

    size_t commaPos = childrenData.find(", ");
    while (commaPos != std::string::npos) {
        std::string childData = childrenData.substr(0, commaPos);
        TreeNode* childNode = new TreeNode(childData);
        languageTree.root->addChild(childNode);

        childrenData = childrenData.substr(commaPos + 2); // Move past the comma and space
        commaPos = childrenData.find(", ");
    }

    // Handle the last child (or the only child if there's no comma)
    TreeNode* lastChildNode = new TreeNode(childrenData);
    languageTree.root->addChild(lastChildNode);

    // Print the tree with "Root-" prefix for the root node
    printTree(languageTree.root, 0, true);

    return 0;
}
