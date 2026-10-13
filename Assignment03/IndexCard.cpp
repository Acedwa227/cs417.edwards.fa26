/*
 * File: IndexCard.cpp
 * Author: Adam Edwards
 * Date: October 13, 2026
 * Purpose: Defines the IndexCard class for CS417 Assignment 3.
 * Template: None (written for this assignment).
 * AI Help: Claude help write the initial version of this file.
 */

#include "IndexCard.h"

IndexCard::IndexCard() : index_number(0), keyword(""), note("") {}

IndexCard::IndexCard(int new_index_number)
    : index_number(new_index_number), keyword(""), note("") {
}

IndexCard::IndexCard(int new_index_number, const std::string& new_keyword,
    const std::string& new_note)
    : index_number(new_index_number), keyword(new_keyword), note(new_note) {
}

int IndexCard::get_index_number() const
{
    return index_number;
}

std::string IndexCard::get_keyword() const
{
    return keyword;
}

std::string IndexCard::get_note() const
{
    return note;
}

bool IndexCard::operator<(const IndexCard& other) const
{
    return index_number < other.index_number;
}

std::ostream& operator<<(std::ostream& out, const IndexCard& card)
{
    out << "#" << card.get_index_number() << " [" << card.get_keyword()
        << "] " << card.get_note();
    return out;
}