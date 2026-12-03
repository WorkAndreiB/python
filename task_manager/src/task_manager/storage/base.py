from abc import ABC, abstractmethod
from task_manager.models import Task, TaskFilter, TaskStatus, TaskPriority

class TaskStorage(ABC):
    @abstractmethod
    def create_and_store_task(self, title: str, description: str, status: TaskStatus = TaskStatus.TODO, 
                        priority: TaskPriority = TaskPriority.MEDIUM) -> Task:
        pass
    
    @abstractmethod
    def store(self, task: Task):
        pass

    @abstractmethod
    def store_all(self, tasks: list[Task]) -> None:
        pass
    
    @abstractmethod
    def get_all(self, filter: TaskFilter | None = None) -> list[Task]:
        pass
    
    @abstractmethod
    def compute_task_id(self) -> int:
        pass
    
    @abstractmethod
    def update(self, task_id: int, task: Task):
        pass
    
    @abstractmethod
    def delete(self, task_id: int):
        pass
    
    # @abstractmethod
    # def get_task(self, task_id: int) -> Task:
    #     pass
    

    

    