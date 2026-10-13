/*
 * File: main.cpp
 * Author: Adam Edwards
 * Date: October 13, 2026
 * Purpose: Menu program for CS417 Assignment 3. Lets the user add,
 *          find, delete, and list index cards stored in a Tree.
 * Template: None (written for this assignment).
 * AI Help: Claude help write the initial version of this program, including
 *          the read_int input helper.
 */

#include <iostream>
#include <limits>
#include <string>

#include "IndexCard.h"
#include "Tree.h"

 /*
  * Keeps asking until the user types a whole number. Without this, a
  * letter typed at a number prompt leaves std::cin stuck in a fail state.
  */
int read_int(const std::string& prompt)
{
    int value;
    std::cout << prompt;
    while (!(std::cin >> value))
    {
        std::cin.clear();
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
        std::cout << "Please enter a whole number: ";
    }
    /* drop the leftover newline so a later getline() does not read it */
    std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
    return value;
}

void show_menu()
{
    std::cout << std::endl;
    std::cout << "===== Index Card Deck =====" << std::endl;
    std::cout << "1. Add a card" << std::endl;
    std::cout << "2. Find a card by number" << std::endl;
    std::cout << "3. Delete a card" << std::endl;
    std::cout << "4. Show cards in-order" << std::endl;
    std::cout << "5. Show cards pre-order" << std::endl;
    std::cout << "6. Show cards post-order" << std::endl;
    std::cout << "7. Quit" << std::endl;
}

void add_card(Tree<IndexCard>& deck)
{
    int number = read_int("Index number: ");

    /* index numbers must be unique, so reject one already in use */
    if (deck.contains(IndexCard(number)))
    {
        std::cout << "Card #" << number << " already exists. Card not added."
            << std::endl;
        return;
    }

    std::string keyword;
    std::string note;
    std::cout << "Keyword: ";
    std::getline(std::cin, keyword);
    std::cout << "Note: ";
    std::getline(std::cin, note);

    deck.insert(IndexCard(number, keyword, note));
    std::cout << "Card #" << number << " added." << std::endl;
}

void find_card(const Tree<IndexCard>& deck)
{
    int number = read_int("Index number to find: ");

    if (deck.contains(IndexCard(number)))
    {
        std::cout << deck.find(IndexCard(number)) << std::endl;
    }
    else
    {
        std::cout << "No card #" << number << " in the deck." << std::endl;
    }
}

void delete_card(Tree<IndexCard>& deck)
{
    int number = read_int("Index number to delete: ");

    if (deck.contains(IndexCard(number)))
    {
        deck.remove(IndexCard(number));
        std::cout << "Card #" << number << " deleted." << std::endl;
    }
    else
    {
        std::cout << "No card #" << number << " in the deck." << std::endl;
    }
}

int main()
{
    Tree<IndexCard> deck;
    int choice = 0;

    while (choice != 7)
    {
        show_menu();
        choice = read_int("Choice: ");
        std::cout << std::endl;

        if (choice == 1)
        {
            add_card(deck);
        }
        else if (choice == 2)
        {
            find_card(deck);
        }
        else if (choice == 3)
        {
            delete_card(deck);
        }
        else if (choice >= 4 && choice <= 6 && deck.is_empty())
        {
            std::cout << "The deck is empty." << std::endl;
        }
        else if (choice == 4)
        {
            deck.inorder();
        }
        else if (choice == 5)
        {
            deck.preorder();
        }
        else if (choice == 6)
        {
            deck.postorder();
        }
        else if (choice == 7)
        {
            std::cout << "Goodbye." << std::endl;
        }
        else
        {
            std::cout << "Please choose 1 through 7." << std::endl;
        }
    }

    return 0;
}