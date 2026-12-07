def get_words():
    """Collect words from the user to fill in the Mad Libs story."""
    words = {}
    
    prompts = [
        ("adjective_1", "Enter an adjective: "),
        ("noun_1", "Enter a noun: "),
        ("verb_1", "Enter a verb (past tense): "),
        ("adjective_2", "Enter another adjective: "),
        ("noun_2", "Enter another noun: "),
        ("number", "Enter a number: "),
        ("adjective_3", "Enter another adjective: "),
        ("verb_2", "Enter another verb (present tense): "),
        ("noun_3", "Enter another noun: "),
        ("body_part", "Enter a body part: "),
        ("adjective_4", "Enter another adjective: "),
        ("verb_3", "Enter another verb (past tense): "),
        ("silly_word", "Enter a silly word: "),
    ]
    
    print("\n" + "="*50)
    print("Welcome to Mad Libs Story Generator!")
    print("="*50)
    print("Enter the following words (be creative and funny!):\n")
    
    for key, prompt in prompts:
        words[key] = input(prompt).strip()
    
    return words


def create_story(words):
    """Create the Mad Libs story using the collected words."""
    story = f"""
    
    === YOUR CRAZY STORY ===
    
    Once upon a time, there was a {words['adjective_1']} {words['noun_1']} who 
    {words['verb_1']} across a {words['adjective_2']} {words['noun_2']}. 
    
    The {words['noun_1']} discovered {words['number']} {words['adjective_3']} 
    treasures hidden in a {words['noun_3']}. Without thinking, it began to 
    {words['verb_2']} wildly, flapping its {words['body_part']} in the air.
    
    Suddenly, a {words['adjective_4']} wizard appeared and {words['verb_3']} 
    a spell that turned everything into {words['silly_word']}!
    
    The end!
    
    """
    return story


def main():
    """Main function to run the Mad Libs generator."""
    words = get_words()
    story = create_story(words)
    print(story)
    
    # Option to play again
    while True:
        play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            words = get_words()
            story = create_story(words)
            print(story)
        elif play_again in ['no', 'n']:
            print("\nThanks for playing Mad Libs! Goodbye!")
            break
        else:
            print("Please enter 'yes' or 'no'.")


if __name__ == "__main__":
    main()
