import csv
import os


def ask_for_number(question, minimum=0, maximum=None):
    while True:
        try:
            number = int(input(question))

            if number < minimum:
                print(f"Invalid input. The number must be at least {minimum}.")
            elif maximum is not None and number > maximum:
                print(f"Invalid input. The number must be at most {maximum}.")
            else:
                return number

        except ValueError:
            print("Please type a whole number.")


def calculate_adr(damage, rounds):
    return damage / rounds


def ask_for_result():
    while True:
        answer = input("Did you win or lose? (win/loss or w/l): ").lower()

        if answer in ("win", "w"):
            return "win"
        elif answer in ("loss", "l"):
            return "loss"
        else:
            print("Please type 'win' or 'loss'.")


def save_match(match):
    filename = "matches.csv"
    fieldnames = ["kills", "deaths", "kd_ratio", "adr", "result"]

    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow(match)


def load_matches():
    matches = []

    if os.path.isfile("matches.csv"):
        with open("matches.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                matches.append(row)

    return matches


def calculate_win_rate(matches):
    if not matches:
        return 0.0

    wins = sum(1 for match in matches if match["result"] == "win")

    return (wins / len(matches)) * 100


def calculate_average(matches, column):
    if not matches:
        return 0.0

    total = 0

    for row in matches:
        total += float(row[column])

    return total / len(matches)


def ask_for_damage(rounds, min_adr=10, max_adr=200):
    while True:
        damage = ask_for_number(
            "How much damage did you deal in the match? "
        )

        adr = calculate_adr(damage, rounds)

        if min_adr <= adr <= max_adr:
            return damage

        print(
            f"That gives an ADR of {adr:.0f}, "
            "which looks unrealistic. Check your numbers."
        )


def main():
    print("CS2 Performance Analyzer")
    print("-------------------------")

def main():
    print("CS2 Performance Analyzer")
    print("-------------------------")

    rounds_played = ask_for_number(
        "How many rounds did you play in the match? ",
        minimum=13,
        maximum=60
    )

    kills = ask_for_number(
        "How many kills did you get in the match? ",
        maximum=rounds_played * 5
    )

    deaths = ask_for_number(
        "How many deaths did you have? ",
        maximum=rounds_played
    )

    if deaths == 0:
        kd_ratio = kills
    else:
        kd_ratio = kills / deaths

    damage_dealt = ask_for_damage(rounds_played)

    adr = calculate_adr(damage_dealt, rounds_played)

    result = ask_for_result()

    match_stats = {
        "kills": kills,
        "deaths": deaths,
        "kd_ratio": kd_ratio,
        "adr": adr,
        "result": result
    }

    print("\nMatch Statistics")
    print("-------------------------")
    print(f"K/D Ratio: {match_stats['kd_ratio']:.2f}")
    print(f"Kills: {match_stats['kills']}")
    print(f"Deaths: {match_stats['deaths']}")
    print(f"ADR: {match_stats['adr']:.2f}")
    print(f"Result: {match_stats['result'].capitalize()}")

    save_match(match_stats)
    print("\nMatch saved to matches.csv!")

    all_matches = load_matches()
    print(f"You have {len(all_matches)} matches saved.")

    win_rate = calculate_win_rate(all_matches)
    print(f"Win rate: {win_rate:.1f}%")

    average_kd = calculate_average(all_matches, "kd_ratio")
    average_adr = calculate_average(all_matches, "adr")

    print(f"Average K/D: {average_kd:.2f}")
    print(f"Average ADR: {average_adr:.2f}")
    average_kills = calculate_average(all_matches, "kills")
    print(f"Average Kills: {average_kills:.2f}")


if __name__ == "__main__":
    main()