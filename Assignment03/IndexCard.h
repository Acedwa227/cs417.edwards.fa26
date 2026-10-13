/*
 * File: IndexCard.h
 * Author: Adam Edwards
 * Date: October 13, 2026
 * Purpose: Declares the IndexCard class stored in the Tree for
 *          CS417 Assignment 3. Cards are ordered by index number.
 * Template: None (written for this assignment).
 * AI Help: Claude help write the initial version of this class.
 */

#ifndef INDEXCARD_H
#define INDEXCARD_H

#include <iostream>
#include <string>

class IndexCard
{
public:
    /* Default card, needed so Tree::find() can return an empty card */
    IndexCard();

    /* Number-only card, used as a search key for find() and remove() */
    IndexCard(int new_index_number);

    /* Full card */
    IndexCard(int new_index_number, const std::string& new_keyword,
        const std::string& new_note);

    int get_index_number() const;
    std::string get_keyword() const;
    std::string get_note() const;

    /* Cards sort by index number only, so the tree orders by number */
    bool operator<(const IndexCard& other) const;

private:
    int index_number;
    std::string keyword;
    std::string note;
};

/* Prints a card so the tree traversals can display it */
std::ostream& operator<<(std::ostream& out, const IndexCard& card);

#endif