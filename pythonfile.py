def run():
    print("""
    Welcome to Blitz Tally!
    First player to reach 75 points is the WINNER!
    """)
    
    # 1. Setup Players
    # We use a list to store dictionaries. Each dictionary is one player.
    players = [] 
    
    try:
        num_players = int(input("Please choose the amount of players (2-4): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    # Create the players dynamically
    for i in range(num_players):
        name = input(f"Player {i+1} name: ")
        # We initialize their score at 0
        players.append({"name": name, "score": 0})

    game_over = False
    round_num = 1

    # 2. The Game Loop
    # This loop keeps running until game_over becomes True
    while not game_over:
        print(f"\n--- ROUND {round_num} ---")
        
        # Ask each player for their score
        for player in players:
            print(f"\n{player['name']}'s turn:")
            try:
                blitz_left = int(input(f"Cards left in Blitz Pile: "))
                dutch_made = int(input(f"Cards placed in Dutch Piles: "))
                
                # Calculate round score: Dutch - (2 * Blitz)
                round_score = dutch_made - (blitz_left * 2)
                
                # Add to total score
                player['score'] += round_score
                print(f"Round score: {round_score}")
                print(f"Total Score: {player['score']}")
                
            except ValueError:
                print("Invalid input! counting as 0 for this round to avoid crash.")

        # 3. Check for a Winner
        # We sort the players list by score (highest to lowest) to find the leader
        players.sort(key=lambda x: x['score'], reverse=True)
        leader = players[0]

        print("\n--- LEADERBOARD ---")
        for p in players:
            print(f"{p['name']}: {p['score']}")

        # Check if the highest score is >= 75
        if leader['score'] >= 75:
            print(f"\n\nWINNER!!! {leader['name']} has won with {leader['score']} points!")
            game_over = True
        else:
            round_num += 1
            input("\nPress Enter to start the next round...")

if __name__ == "__main__":
    run()
