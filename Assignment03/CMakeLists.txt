# File: CMakeLists.txt
# Author: Adam Edwards
# Purpose: Build file for CS417 Assignment 3 (Tree ADT and index cards)
# AI Help: Claude wrote this build file

cmake_minimum_required(VERSION 3.16)
project(IndexCards CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(index_cards main.cpp IndexCard.cpp)