from experiments import Experiment
import json as js
from pathlib import Path as pl
class ExperimentManager:
    BasePath = pl(__file__).parent/"Data"
    BasePath.mkdir(parents=True, exist_ok=True)
    expFile=BasePath/"experiment.json"
    def __init__(self,file_Path=expFile):
        self.file_Path = file_Path
        self.file_Path.touch(exist_ok=True)
        self.exp = []
        self.loadData()
    def loadData(self):
        self.exp.clear()
        try:
            with open(self.file_Path, 'r') as f:
                data = js.load(f)
                for exp_data in data:
                    experiment = Experiment.from_dict(exp_data)
                    self.exp.append(experiment)
        except FileNotFoundError:
            print(f"File {self.file_Path} not found.")
        except js.JSONDecodeError:
            print(f"Error decoding JSON from file {self.file_Path}.")
        except Exception as e:
            print(f"An error occurred: {e}")
    def SaveData(self):
        try:
            with open(self.file_Path, 'w') as f:
                data = []

                for experiment in self.exp:
                    data.append(experiment.to_dict())

                js.dump(data,f,indent=4)
            print(f"Data saved to {self.file_Path}")
        except Exception as e:
            print(f"An error occurred while saving data: {e}")
    def findExperimentById(self, id):
        for experiment in self.exp:
            if experiment.id == id:
                return experiment
        return None        
    def AddExperiment(self,data):
        self.exp.append(Experiment.from_dict(data))
        self.SaveData()
    def ViewExperiments(self):
        if not self.exp:
            print("No experiments found.")
            return
        for experiment in self.exp:
            print(experiment)
    def DeleteExperiment(self,id):
        experiment = self.findExperimentById(id)
        if experiment:
            self.exp.remove(experiment)
            self.SaveData()
            print(f"Experiment with id {id} deleted.")
        else:
            print(f"No experiment found with id {id}.")
    def UpdateExperiment(self,id):
        experiment = self.findExperimentById(id)
        if experiment:
            print("Current Values:")
            for key, value in experiment.to_dict().items():
                print(f"  {key}: {value}")
            print("Enter new values (leave blank to keep current value):")
            for key in experiment.to_dict().keys():
                if key == "id":
                    continue  
                else:
                    if key == "accuracy" or key == "loss" or key == "learning_rate":
                        new_value = input(f"  {key} (current: {getattr(experiment, key)}): ")
                        if new_value:
                            setattr(experiment, key, float(new_value))
                    else:
                        new_value = input(f"  {key} (current: {getattr(experiment, key)}): ")
                        if new_value:
                            setattr(experiment, key, new_value)
            self.SaveData()
            print(f"Experiment with id {id} updated.")
            return
        else:
            print(f"No experiment found with id {id}.")
    def search_by_id(self, id):
        for experiment in self.exp:
            if experiment.id == id:
                print(experiment)
                return
        print(f"No experiment found with id {id}.")

    def search_by_model(self, model):
        for experiment in self.exp:
            if experiment.model == model:
                print(experiment)
                return
        print(f"No experiment found with model {model}.")

    def search_by_dataset(self, dataset):
        for experiment in self.exp:
            if experiment.dataset == dataset:
                print(experiment)
                return
        print(f"No experiment found with dataset {dataset}.")

    def search_by_optimizer(self, optimizer):
        for experiment in self.exp:
            if experiment.optimizer == optimizer:
                print(experiment)
                return
        print(f"No experiment found with optimizer {optimizer}.")

    def show_statistics(self):
        if not self.exp:
            print("No experiments found.")
            return
        else:
            total_experiments = len(self.exp)
            highest_accuracy = max((experiment.accuracy for experiment in self.exp), default=None)
            lowestAccuracy = min((experiment.accuracy for experiment in self.exp), default=None)
            AverageAccuracy = sum((experiment.accuracy for experiment in self.exp), 0) / total_experiments if total_experiments > 0 else None
            HighestLoss = max((experiment.loss for experiment in self.exp), default=None)
            lowest_loss = min((experiment.loss for experiment in self.exp), default=None)
            MostUsedModel = max((experiment.model for experiment in self.exp), key=lambda x: sum(1 for e in self.exp if e.model == x), default=None)
            MostUsedDataset = max((experiment.dataset for experiment in self.exp), key=lambda x: sum(1 for e in self.exp if e.dataset == x), default=None)
            print(f"Total experiments: {total_experiments}")
            print(f"Highest accuracy: {highest_accuracy}")
            print(f"Lowest loss: {lowest_loss}")
            print(f"Most used model: {MostUsedModel}")
            print(f"Most used dataset: {MostUsedDataset}")
            print(f"Average accuracy: {AverageAccuracy}")
            print(f"Lowest accuracy: {lowestAccuracy}")
            print(f"Highest loss: {HighestLoss}")

    def generate_next_id(self):
        if not self.exp:
            return 1
        return max(experiment.id for experiment in self.exp) + 1