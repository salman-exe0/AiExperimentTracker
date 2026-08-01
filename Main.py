from experimentManager import ExperimentManager
import datetime
print("Starting Experiment Manager...")
experiment_manager = ExperimentManager()
while True:
    print("\nOptions:")
    print("1. Add Experiment")
    print("2. View Experiments")
    print("3. Delete Experiment")
    print("4. Update Experiment")
    print("5. Search by ID")
    print("6. Search by Model")
    print("7. Search by Dataset")
    print("8. Search by Optimizer")
    print("9. Show Statistics")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        id = experiment_manager.generate_next_id()
        model = input("Enter model name: ")
        dataset = input("Enter dataset name: ")
        accuracy = float(input("Enter accuracy: "))
        loss = float(input("Enter loss: "))
        learning_rate = float(input("Enter learning rate: "))
        epochs = int(input("Enter number of epochs: "))
        optimizer = input("Enter optimizer name: ")
        date_created = datetime.datetime.now().strftime("%Y-%m-%d")
        my_experiment = {
            "id": id,
            "model": model,
            "dataset": dataset,
            "accuracy": accuracy,
            "loss": loss,
            "learning_rate": learning_rate,
            "epochs": epochs,
            "optimizer": optimizer,
            "date_created": date_created
        }
        experiment_manager.AddExperiment(my_experiment)
    elif choice == "2":
        experiment_manager.ViewExperiments()
    elif choice == "3":
        id = int(input("Enter experiment ID to delete: "))
        experiment_manager.DeleteExperiment(id)
    elif choice == "4":
        id = int(input("Enter experiment ID to update: "))
        experiment_manager.UpdateExperiment(id)
    elif choice == "5":
        id = int(input("Enter experiment ID to search: "))
        experiment_manager.search_by_id(id)
    elif choice == "6":
        model = input("Enter model name to search: ")
        experiment_manager.search_by_model(model)
    elif choice == "7":
        dataset = input("Enter dataset name to search: ")
        experiment_manager.search_by_dataset(dataset)
    elif choice == "8":
        optimizer = input("Enter optimizer name to search: ")
        experiment_manager.search_by_optimizer(optimizer)
    elif choice == "9":
        experiment_manager.show_statistics()
    elif choice == "10":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")