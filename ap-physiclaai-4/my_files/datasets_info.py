from lerobot.datasets.lerobot_dataset import LeRobotDataset


dataset_eval = LeRobotDataset(
    repo_id="eval",          # произвольное имя, используется только для идентификации
    root="dataset/eval"      # фактический локальный путь
)

dataset_1k = LeRobotDataset(
    repo_id="1k",         
    root="dataset/train_1k"
)

dataset_10k = LeRobotDataset(
    repo_id="eval",         
    root="dataset/train_10k"
)

print("eval: ", dataset_eval.meta.total_episodes)
print("1k: ", dataset_1k.meta.total_episodes)
print("10k: ", dataset_10k.meta.total_episodes)


