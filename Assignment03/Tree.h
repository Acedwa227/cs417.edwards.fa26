/*
 * File: Tree.h
 * Author: Adam Edwards
 * Date: October 13, 2026
 * Purpose: Template binary search tree ADT for CS417 Assignment 3.
 * Template: Node/root layout, copy and move operations follow the
 *           Tree<T> example in the CS417 Module 2A slides (smart pointers).
 * AI Help: Claude help write the initial version of this class, including the
 *          recursive insert/remove helpers and the traversals.
 */

#ifndef TREE_H
#define TREE_H

#include <iostream>
#include <memory>

 /*
  * The tree only compares keys with operator<, so any type stored here
  * needs operator< (for ordering) and operator<< (for printing).
  * Two keys are treated as equal when neither is less than the other.
  */
template <typename type>
class Tree
{
public:
    /* Default constructor: an empty tree */
    Tree() {}

    /* One-node tree */
    Tree(const type& key) : root(new Node(key)) {}

    /* Copy constructor: deep copy, starting from the other tree's root */
    Tree(const Tree<type>& other)
    {
        if (!other.is_empty())
        {
            root.reset(new Node(*other.root));
        }
    }

    /* Copy assignment: clear this tree, then deep copy the other one */
    Tree<type>& operator=(const Tree<type>& other)
    {
        if (this == &other)
        {
            return *this;
        }
        root.reset(nullptr);
        if (!other.is_empty())
        {
            root.reset(new Node(*other.root));
        }
        return *this;
    }

    /* Move constructor: take the other tree's nodes instead of copying */
    Tree(Tree<type>&& other) : root(std::move(other.root)) {}

    /* Move assignment */
    Tree<type>& operator=(Tree<type>&& other)
    {
        if (this != &other)
        {
            root = std::move(other.root);
        }
        return *this;
    }

    /*
     * No destructor needed: each unique_ptr deletes its own node,
     * and each node's unique_ptrs delete its children.
     */

    bool is_empty() const
    {
        return root == nullptr;
    }

    /* True if key is in the tree. Call this before find(). */
    bool contains(const type& key) const
    {
        return find_node(key) != nullptr;
    }

    /*
     * Returns the stored copy of key. If key is not in the tree this
     * returns a default-constructed type, so check contains() first.
     */
    type find(const type& key) const
    {
        const Node* found = find_node(key);
        if (found == nullptr)
        {
            return type();
        }
        return found->value;
    }

    /* Adds key in sorted position. Duplicate keys are ignored. */
    void insert(const type& key)
    {
        insert_node(root, key);
    }

    /* Named remove because delete is a C++ keyword */
    void remove(const type& key)
    {
        remove_node(root, key);
    }

    void inorder() const
    {
        inorder_node(root.get());
    }

    void preorder() const
    {
        preorder_node(root.get());
    }

    void postorder() const
    {
        postorder_node(root.get());
    }

private:
    /* struct so Tree can reach the members directly */
    struct Node
    {
        type value;
        std::unique_ptr<Node> left;
        std::unique_ptr<Node> right;

        Node(const type& new_value) : value(new_value) {}

        /* Copying a node copies its whole subtree */
        Node(const Node& other) : value(other.value)
        {
            if (other.left)
            {
                left.reset(new Node(*other.left));
            }
            if (other.right)
            {
                right.reset(new Node(*other.right));
            }
        }
    };

    std::unique_ptr<Node> root;

    /* Walks down from the root; returns nullptr if key is not found */
    const Node* find_node(const type& key) const
    {
        const Node* current = root.get();
        while (current != nullptr)
        {
            if (key < current->value)
            {
                current = current->left.get();
            }
            else if (current->value < key)
            {
                current = current->right.get();
            }
            else
            {
                return current;
            }
        }
        return nullptr;
    }

    /* node is passed by reference so a new child can be attached to it */
    void insert_node(std::unique_ptr<Node>& node, const type& key)
    {
        if (!node)
        {
            node.reset(new Node(key));
        }
        else if (key < node->value)
        {
            insert_node(node->left, key);
        }
        else if (node->value < key)
        {
            insert_node(node->right, key);
        }
        /* otherwise it is a duplicate, so do nothing */
    }

    void remove_node(std::unique_ptr<Node>& node, const type& key)
    {
        if (!node)
        {
            return; /* key not in tree */
        }

        if (key < node->value)
        {
            remove_node(node->left, key);
        }
        else if (node->value < key)
        {
            remove_node(node->right, key);
        }
        else if (!node->left)
        {
            /* zero or one child: the right child (maybe null) takes its place */
            node = std::move(node->right);
        }
        else if (!node->right)
        {
            /* only a left child: it takes this node's place */
            node = std::move(node->left);
        }
        else
        {
            /*
             * Two children: copy in the smallest value from the right
             * subtree, then remove that value from the right subtree.
             */
            const Node* smallest = node->right.get();
            while (smallest->left)
            {
                smallest = smallest->left.get();
            }
            node->value = smallest->value;
            remove_node(node->right, node->value);
        }
    }

    void inorder_node(const Node* node) const
    {
        if (node != nullptr)
        {
            inorder_node(node->left.get());
            std::cout << node->value << std::endl;
            inorder_node(node->right.get());
        }
    }

    void preorder_node(const Node* node) const
    {
        if (node != nullptr)
        {
            std::cout << node->value << std::endl;
            preorder_node(node->left.get());
            preorder_node(node->right.get());
        }
    }

    void postorder_node(const Node* node) const
    {
        if (node != nullptr)
        {
            postorder_node(node->left.get());
            postorder_node(node->right.get());
            std::cout << node->value << std::endl;
        }
    }
};

#endif