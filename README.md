Ever get bored of casing your code like or normal person?
This Python script takes that idea way too far, generating **millions of new casing styles** by randomly picking from a set of premade functions and slapping a random animal name on it.

[Read how this came to be](https://blog.noomstuff.com/posts/animal-casing/)

---

## Features

* Attempts to **split other casing methods**
* Applies a random **base style**:
* Runs **2–5 random word-level mutations**, like:
* Applies **0–2 final tweaks**:
* Randomly **replaces spaces** other spacing characters.
* Names the new casing by picking from a list of **200+ animals**.
* Can **show what steps it took** to make the casing.

---

## Installation

Download and run the script lol
You only need Python, no other dependencies required.

---

## Usage

Run the script and type a message:

Example:

```
Enter your message:
> Animal Casing Generator

taRSIER—CasInG_:
ANIMaL—cAsING—genERATor_
```

Show the operations that were applied:

```
Type 'view' to view operations or press [Enter] to exit...
> view

Split message: False
Base operation: Random
Word operations: Flip middle, Flip first, Flip last, Flip alternate word
Final operation: Suffix underscore, Flip last
Space operation: Emdash
```

---

## Big Numbers

Between base styles, word mutations, final tweaks, and spacing changes, there are at least:

```
3,668,328 unique casing variants
```

But that’s *not even counting* the input dependant changes.
For just “hello world”, the actual number gets into the **billions**.
