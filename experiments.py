class Experiment:
    def __init__(self,id,model,dataset,accuracy,loss,learning_rate,epochs,optimizer,date_created):
        self.id = id
        self.model = model
        self.dataset = dataset
        self.accuracy = accuracy
        self.loss = loss
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.optimizer = optimizer
        self.date_created = date_created
        
    def to_dict(self):
        mydicy={
            "id":self.id,
            "model":self.model,
            "dataset":self.dataset,
            "accuracy":self.accuracy,
            "loss":self.loss,
            "learning_rate":self.learning_rate,
            "epochs":self.epochs,
            "optimizer":self.optimizer,
            "date_created":self.date_created
        }
        return mydicy
    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            model=data["model"],
            dataset=data["dataset"],
            accuracy=data["accuracy"],
            loss=data["loss"],
            learning_rate=data["learning_rate"],
            epochs=data["epochs"],
            optimizer=data["optimizer"],
            date_created=data["date_created"]
        )
    def __str__(self):
        return f"--------------------------\nid\t\t: {self.id}\nmodel\t\t: {self.model}\ndataset\t\t: {self.dataset}\naccuracy\t\t: {self.accuracy}\nloss\t\t: {self.loss}\nlearning_rate\t\t: {self.learning_rate}\nepochs\t\t: {self.epochs}\noptimizer\t\t: {self.optimizer}\ndate_created\t\t: {self.date_created}\n--------------------------"
