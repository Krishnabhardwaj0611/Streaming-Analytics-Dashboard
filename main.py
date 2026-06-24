from src.dashboard import Dashboard

dashboard = Dashboard()

while True:

    print("\n")
    print("=" * 40)
    print("STREAMING ANALYTICS DASHBOARD")
    print("=" * 40)

    print("1. Summary")
    print("2. Top Genres")
    print("3. Top Countries")
    print("4. Platform Comparison")
    print("5. Generate Charts")
    print("6. Exit")

    choice = input("\nEnter choice: ").strip()

    if choice == "1":

        dashboard.summary()

    elif choice == "2":

        dashboard.top_genres()

    elif choice == "3":

        dashboard.top_countries()

    elif choice == "4":

        dashboard.platform_comparison()

    elif choice == "5":

        dashboard.generate_visualizations()

    elif choice == "6":

        print("\nThank you for using the dashboard.")
        break

    else:

        print("\nInvalid Choice. Try again.")