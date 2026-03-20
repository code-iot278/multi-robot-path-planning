import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Load CSV
# -----------------------------
csv_path = "/content/drive/MyDrive/Colab Notebooks/EV_Charging_Infrastructure_Datasetfinal (2).csv"
df = pd.read_csv(csv_path)

# -----------------------------
# Total nodes
# -----------------------------
total_nodes = len(df)
print("Total nodes available in dataset:", total_nodes)

# -----------------------------
# User node input
# -----------------------------
user_nodes = int(input("Enter number of nodes to display: "))

if user_nodes > total_nodes:

    print("\n⚠ POPUP MESSAGE")
    print("Only", total_nodes, "nodes available in dataset.")
    print("Please enter value <=", total_nodes)

else:

    df = df.head(user_nodes)

    # -----------------------------
    # Node Size
    # -----------------------------
    df['Node_Size'] = df['Battery_Capacity_kWh'] * 8

    # -----------------------------
    # Vehicle Type
    # -----------------------------
    if 'Vehicle_Type' not in df.columns:
        vehicle_types = ['Car','Bus','Van','Bike','Auto']
        df['Vehicle_Type'] = np.random.choice(vehicle_types, size=len(df))

    # -----------------------------
    # Color Map
    # -----------------------------
    color_map = {
        'Car':'red',
        'Bus':'green',
        'Van':'blue',
        'Bike':'yellow',
        'Auto':'pink'
    }

    df['Color'] = df['Vehicle_Type'].map(color_map)

    # -----------------------------
    # Better Node Spacing
    # -----------------------------
    grid_size = int(np.ceil(np.sqrt(len(df))))

    # Increase spacing
    x_positions = np.linspace(10, 190, grid_size)
    y_positions = np.linspace(10, 190, grid_size)

    xx,yy = np.meshgrid(x_positions,y_positions)

    xx = xx.flatten()[:len(df)]
    yy = yy.flatten()[:len(df)]

    np.random.seed(42)

    df['Node_X'] = xx + np.random.uniform(-3,3,len(df))
    df['Node_Y'] = yy + np.random.uniform(-3,3,len(df))

    # -----------------------------
    # Plot
    # -----------------------------
    plt.figure(figsize=(16,12))

    for vtype in df['Vehicle_Type'].unique():

        subset = df[df['Vehicle_Type']==vtype]

        plt.scatter(
            subset['Node_X'],
            subset['Node_Y'],
            s=subset['Node_Size'],
            color=color_map.get(vtype,'gray'),
            edgecolors='black',
            linewidth=1.5,
            alpha=0.85,
            label=vtype
        )

    # -----------------------------
    # Titles
    # -----------------------------
    plt.title("Vehicle Nodes by Type", fontsize=22, fontweight='bold')
    plt.xlabel("X Coordinate", fontsize=18, fontweight='bold')
    plt.ylabel("Y Coordinate", fontsize=18, fontweight='bold')

    # -----------------------------
    # Bigger Legend Box
    # -----------------------------
    plt.legend(
        title="Vehicle Types",
        title_fontsize=22,
        fontsize=18,
        markerscale=2.2,
        bbox_to_anchor=(1.05,0.5),
        loc='center left',
        frameon=True,
        edgecolor='black',
        borderpad=2.2,
        labelspacing=1.6,
        handlelength=3
    )

    plt.tight_layout()
    plt.show()
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Load CSV
# -----------------------------
csv_path = "/content/drive/MyDrive/Colab Notebooks/EV_Charging_Infrastructure_Datasetfinal (2).csv"
df = pd.read_csv(csv_path)

# -----------------------------
# Total nodes
# -----------------------------
total_nodes = len(df)
print("Total nodes available in dataset:", total_nodes)

# -----------------------------
# User node input
# -----------------------------
user_nodes = int(input("Enter number of nodes to display: "))

if user_nodes > total_nodes:

    print("\n⚠ POPUP MESSAGE")
    print("Only", total_nodes, "nodes available in dataset.")
    print("Please enter value <=", total_nodes)

else:

    df = df.head(user_nodes)

    # -----------------------------
    # Node size
    # -----------------------------
    df['Node_Size'] = df['Battery_Capacity_kWh'] * 6

    # -----------------------------
    # Vehicle Types (if missing)
    # -----------------------------
    if 'Vehicle_Type' not in df.columns:
        vehicle_types = ['Car','Bus','Van','Bike','Auto']
        df['Vehicle_Type'] = np.random.choice(vehicle_types, size=len(df))

    # -----------------------------
    # Color Map
    # -----------------------------
    color_map = {
        'Car':'red',
        'Bus':'green',
        'Van':'blue',
        'Bike':'yellow',
        'Auto':'pink'
    }

    df['Color'] = df['Vehicle_Type'].map(color_map)

    # -----------------------------
    # Destination selection (6 nodes)
    # -----------------------------
    np.random.seed(10)
    destination_nodes = np.random.choice(df.index, 6, replace=False)

    df['Node_Type'] = 'Source'
    df.loc[destination_nodes, 'Node_Type'] = 'Destination'

    # -----------------------------
    # Node positions
    # -----------------------------
    grid_size = int(np.ceil(np.sqrt(len(df))))

    x_positions = np.linspace(10,200,grid_size)
    y_positions = np.linspace(10,200,grid_size)

    xx,yy = np.meshgrid(x_positions,y_positions)

    xx = xx.flatten()[:len(df)]
    yy = yy.flatten()[:len(df)]

    np.random.seed(42)

    df['Node_X'] = xx + np.random.uniform(-3,3,len(df))
    df['Node_Y'] = yy + np.random.uniform(-3,3,len(df))

    # -----------------------------
    # Plot
    # -----------------------------
    plt.figure(figsize=(16,12))

    # SOURCE nodes (vehicle colors)
    source = df[df['Node_Type']=="Source"]

    plt.scatter(
        source['Node_X'],
        source['Node_Y'],
        s=source['Node_Size'],
        c=source['Color'],
        edgecolors='black'
    )

    # DESTINATION nodes
    dest = df[df['Node_Type']=="Destination"]

    plt.scatter(
        dest['Node_X'],
        dest['Node_Y'],
        s=dest['Node_Size']*2,
        color='black',
        marker='*',
        edgecolors='black',
        label='Destination Node'
    )

    # -----------------------------
    # Titles
    # -----------------------------
    plt.title("EV Network: Vehicle Nodes and Destination Stations",
              fontsize=22,fontweight='bold')

    plt.xlabel("X Coordinate",fontsize=18,fontweight='bold')
    plt.ylabel("Y Coordinate",fontsize=18,fontweight='bold')

    # -----------------------------
    # Legend (Vehicle Types)
    # -----------------------------
    for vehicle, color in color_map.items():
        plt.scatter([], [], c=color, label=vehicle)

    plt.scatter([], [], c='black', marker='*', label='Destination Node')

    plt.legend(
        title="Vehicle Types",
        title_fontsize=20,
        fontsize=16,
        markerscale=2,
        bbox_to_anchor=(1.05,0.5),
        loc='center left',
        frameon=True,
        edgecolor='black',
        borderpad=2
    )

    plt.tight_layout()
    plt.show()
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, RegularPolygon
import numpy as np
import random
import gym
from gym import spaces
import torch
import torch.nn as nn
import torch.optim as optim

# ==========================================================
# 1. ENVIRONMENT (Lower-Level: Driver Behavior + Uncertainty)
# ==========================================================
class EVEnv(gym.Env):
    def __init__(self, n_stations=5):
        super(EVEnv, self).__init__()

        self.n_stations = n_stations

        # State: [SOC, traffic, queue, price]
        self.observation_space = spaces.Box(low=0, high=1, shape=(4,))
        self.action_space = spaces.Discrete(n_stations)

    def reset(self):
        self.state = np.random.rand(4)  # stochastic initialization
        return self.state

    def step(self, action):
        soc, traffic, queue, price = self.state

        # stochastic updates
        traffic = np.clip(traffic + np.random.normal(0, 0.1), 0, 1)
        queue = np.clip(queue + np.random.normal(0, 0.1), 0, 1)

        # reward (multi-objective)
        travel_cost = traffic
        waiting_cost = queue
        price_cost = price
        anxiety = 1 - soc

        reward = -(0.4 * travel_cost +
                   0.3 * waiting_cost +
                   0.2 * price_cost +
                   0.1 * anxiety)

        # update SOC
        soc = np.clip(soc - 0.1, 0, 1)

        self.state = np.array([soc, traffic, queue, price])
        done = soc <= 0.1

        return self.state, reward, done, {}

# ==========================================================
# 2. RL AGENT (DQN for Driver Behavior)
# ==========================================================
class DQN(nn.Module):
    def __init__(self, state_dim, action_dim):
        super(DQN, self).__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 64),
            nn.ReLU(),
            nn.Linear(64, action_dim)
        )

    def forward(self, x):
        return self.net(x)


class RLAgent:
    def __init__(self, state_dim, action_dim):
        self.model = DQN(state_dim, action_dim)
        self.target_model = DQN(state_dim, action_dim)
        self.optimizer = optim.Adam(self.model.parameters(), lr=0.001)

        self.gamma = 0.95
        self.epsilon = 1.0
        self.memory = []

    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, 4)
        state = torch.FloatTensor(state)
        return torch.argmax(self.model(state)).item()

    def store(self, transition):
        self.memory.append(transition)
        if len(self.memory) > 10000:
            self.memory.pop(0)

    def train(self, batch_size=32):
        if len(self.memory) < batch_size:
            return

        batch = random.sample(self.memory, batch_size)

        for state, action, reward, next_state, done in batch:
            state = torch.FloatTensor(state)
            next_state = torch.FloatTensor(next_state)

            target = reward
            if not done:
                target += self.gamma * torch.max(self.target_model(next_state)).item()

            output = self.model(state)
            target_f = output.clone().detach()
            target_f[action] = target

            loss = nn.MSELoss()(output, target_f)

            self.optimizer.zero_grad()
            loss.backward()
            self.optimizer.step()

        # decay exploration
        self.epsilon = max(0.1, self.epsilon * 0.995)

# ==========================================================
# 3. UPPER-LEVEL OPTIMIZATION (Simplified Planning)
# ==========================================================
class UpperLevelOptimizer:
    def __init__(self, n_stations=5):
        self.n_stations = n_stations

    def evaluate(self, station_config):
        """
        station_config: array of capacities
        """
        cost = np.sum(station_config) * 10
        delay_penalty = np.random.rand() * 5
        grid_penalty = np.random.rand() * 5

        return cost + delay_penalty + grid_penalty

    def optimize(self):
        best_config = None
        best_score = float('inf')

        # simple random search (replace with GA / PSO)
        for _ in range(50):
            config = np.random.randint(1, 10, size=self.n_stations)
            score = self.evaluate(config)

            if score < best_score:
                best_score = score
                best_config = config

        return best_config

# ==========================================================
# 4. RL-UBiLO MAIN FRAMEWORK
# ==========================================================
class RL_UBiLO:
    def __init__(self):
        self.env = EVEnv()
        self.agent = RLAgent(state_dim=4, action_dim=5)
        self.upper = UpperLevelOptimizer()

    def train(self, episodes=100):
        for ep in range(episodes):

            # Upper-level planning (periodic update)
            if ep % 10 == 0:
                config = self.upper.optimize()
                print(f"Episode {ep}: Optimal Station Config = {config}")

            state = self.env.reset()

            total_reward = 0

            for t in range(50):
                action = self.agent.act(state)
                next_state, reward, done, _ = self.env.step(action)

                self.agent.store((state, action, reward, next_state, done))
                self.agent.train()

                state = next_state
                total_reward += reward

                if done:
                    break

            print(f"Episode {ep}, Reward: {total_reward:.3f}")

# ==========================================================
# 5. RUN MODEL
# ==========================================================
if __name__ == "__main__":
    model = RL_UBiLO()
    model.train(episodes=50)
# -----------------------------
# Load CSV
# -----------------------------
csv_path = "/content/drive/MyDrive/Colab Notebooks/EV_Charging_Infrastructure_Datasetfinal (2).csv"
df = pd.read_csv(csv_path)

# -----------------------------
# Total nodes
# -----------------------------
total_nodes = len(df)
print("Total nodes available in dataset:", total_nodes)

# -----------------------------
# User node input
# -----------------------------
user_nodes = int(input("Enter number of nodes to display: "))

if user_nodes > total_nodes:

    print("\n⚠ POPUP MESSAGE")
    print("Only", total_nodes, "nodes available in dataset.")
    print("Please enter value <=", total_nodes)

else:

    df = df.head(user_nodes)

    # Node size
    df['Node_Size'] = df['Battery_Capacity_kWh'] * 6

    # Vehicle types
    if 'Vehicle_Type' not in df.columns:
        vehicle_types = ['Car','Bus','Van','Bike','Auto']
        df['Vehicle_Type'] = np.random.choice(vehicle_types, size=len(df))

    # Color map
    color_map = {
        'Car':'red',
        'Bus':'green',
        'Van':'blue',
        'Bike':'yellow',
        'Auto':'pink'
    }

    df['Color'] = df['Vehicle_Type'].map(color_map)

    # Destination selection
    np.random.seed(10)
    destination_nodes = np.random.choice(df.index, 6, replace=False)

    df['Node_Type'] = 'Source'
    df.loc[destination_nodes, 'Node_Type'] = 'Destination'

    # Node positions
    grid_size = int(np.ceil(np.sqrt(len(df))))

    x_positions = np.linspace(10,200,grid_size)
    y_positions = np.linspace(10,200,grid_size)

    xx,yy = np.meshgrid(x_positions,y_positions)

    xx = xx.flatten()[:len(df)]
    yy = yy.flatten()[:len(df)]

    np.random.seed(42)

    df['Node_X'] = xx + np.random.uniform(-3,3,len(df))
    df['Node_Y'] = yy + np.random.uniform(-3,3,len(df))

    # Obstacles
    num_obstacles = 10
    obstacle_x = np.random.uniform(20,180,num_obstacles)
    obstacle_y = np.random.uniform(20,180,num_obstacles)
    obstacle_size = 10

    shapes = ['square','circle','triangle','diamond']

    # Plot
    fig, ax = plt.subplots(figsize=(16,12))

    source = df[df['Node_Type']=="Source"]
    dest = df[df['Node_Type']=="Destination"]

    # Source nodes
    ax.scatter(
        source['Node_X'],
        source['Node_Y'],
        s=source['Node_Size'],
        c=source['Color'],
        edgecolors='black'
    )

    # Destination nodes
    ax.scatter(
        dest['Node_X'],
        dest['Node_Y'],
        s=dest['Node_Size']*2,
        color='black',
        marker='*',
        edgecolors='black',
        label='Destination Node'
    )

    # Draw Obstacles
    for x,y in zip(obstacle_x, obstacle_y):

        shape = np.random.choice(shapes)

        if shape == 'square':
            rect = patches.Rectangle((x,y), obstacle_size, obstacle_size,
                                     linewidth=1, edgecolor='black', facecolor='black')
            ax.add_patch(rect)

        elif shape == 'circle':
            circ = Circle((x,y), obstacle_size/2, color='black')
            ax.add_patch(circ)

        elif shape == 'triangle':
            tri = RegularPolygon((x,y), numVertices=3,
                                 radius=obstacle_size/1.5,
                                 orientation=np.pi/2,
                                 color='black')
            ax.add_patch(tri)

        elif shape == 'diamond':
            dia = RegularPolygon((x,y), numVertices=4,
                                 radius=obstacle_size/1.3,
                                 orientation=np.pi/4,
                                 color='black')
            ax.add_patch(dia)

    # Titles
    plt.title("EV Network with Charging Stations and Obstacles",
              fontsize=22,fontweight='bold')

    plt.xlabel("X Coordinate",fontsize=18,fontweight='bold')
    plt.ylabel("Y Coordinate",fontsize=18,fontweight='bold')

    # Legend
    for vehicle, color in color_map.items():
        ax.scatter([], [], c=color, label=vehicle)

    ax.scatter([], [], c='black', marker='*', label='Destination Node')
    ax.scatter([], [], c='black', marker='s', label='Obstacle')

    plt.legend(
        title="Network Elements",
        title_fontsize=20,
        fontsize=16,
        markerscale=2,
        bbox_to_anchor=(1.05,0.5),
        loc='center left',
        frameon=True,
        edgecolor='black',
        borderpad=2
    )

    plt.tight_layout()
    plt.show()
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
import random

# ==========================================================
# 1. ENVIRONMENT (EV System with Uncertainty)
# ==========================================================
class MarioEVEnv:
    def __init__(self, n_agents=6, n_stations=5):
        self.n_agents = n_agents
        self.n_stations = n_stations

        # State: [SOC, traffic, queue, price, grid_load]
        self.state_dim = 5
        self.action_dim = n_stations

    def reset(self):
        self.states = np.random.rand(self.n_agents, self.state_dim)
        return self.states

    def step(self, actions):
        next_states = []
        rewards = []

        # stochastic global variables
        renewable = np.clip(np.random.normal(0.5, 0.2), 0, 1)
        grid_load = np.clip(np.random.normal(0.6, 0.2), 0, 1)

        for i in range(self.n_agents):
            soc, traffic, queue, price, _ = self.states[i]

            # stochastic updates
            traffic = np.clip(traffic + np.random.normal(0, 0.1), 0, 1)
            queue = np.clip(queue + np.random.normal(0, 0.1), 0, 1)
            price = np.clip(price + np.random.normal(0, 0.05), 0, 1)

            # reward (multi-objective optimization)
            travel_cost = traffic
            wait_cost = queue
            energy_cost = price * (1 - renewable)
            grid_penalty = grid_load
            soc_penalty = 1 - soc

            reward = -(0.25 * travel_cost +
                       0.25 * wait_cost +
                       0.2 * energy_cost +
                       0.2 * grid_penalty +
                       0.1 * soc_penalty)

            # update SOC
            soc = np.clip(soc - 0.1 + renewable * 0.05, 0, 1)

            next_states.append([soc, traffic, queue, price, grid_load])
            rewards.append(reward)

        self.states = np.array(next_states)
        done = np.any(self.states[:, 0] < 0.1)

        return self.states, rewards, done

# ==========================================================
# 2. POLICY NETWORK (Shared Across Agents)
# ==========================================================
class QNetwork(nn.Module):
    def __init__(self, state_dim, action_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, action_dim)
        )

    def forward(self, x):
        return self.net(x)

# ==========================================================
# 3. MULTI-AGENT RL (Centralized Training)
# ==========================================================
class MARIOAgent:
    def __init__(self, state_dim, action_dim):
        self.model = QNetwork(state_dim, action_dim)
        self.target_model = QNetwork(state_dim, action_dim)
        self.optimizer = optim.Adam(self.model.parameters(), lr=0.001)

        self.gamma = 0.95
        self.epsilon = 1.0
        self.memory = []

    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, 4)

        state = torch.FloatTensor(state)
        return torch.argmax(self.model(state)).item()

    def store(self, transition):
        self.memory.append(transition)
        if len(self.memory) > 5000:
            self.memory.pop(0)

    def train(self, batch_size=64):
        if len(self.memory) < batch_size:
            return

        batch = random.sample(self.memory, batch_size)

        for state, action, reward, next_state, done in batch:
            state = torch.FloatTensor(state)
            next_state = torch.FloatTensor(next_state)

            target = reward
            if not done:
                target += self.gamma * torch.max(self.target_model(next_state)).item()

            q_values = self.model(state)
            target_f = q_values.clone().detach()
            target_f[action] = target

            loss = nn.MSELoss()(q_values, target_f)

            self.optimizer.zero_grad()
            loss.backward()
            self.optimizer.step()

        # update target network
        self.target_model.load_state_dict(self.model.state_dict())

        # epsilon decay
        self.epsilon = max(0.1, self.epsilon * 0.995)

# ==========================================================
# 4. INFRASTRUCTURE OPTIMIZATION (Upper-Level)
# ==========================================================
class InfrastructureOptimizer:
    def __init__(self, n_stations=5):
        self.n_stations = n_stations

    def evaluate(self, config):
        """
        config: [capacity, renewable_ratio]
        """
        capacity_cost = np.sum(config[:, 0]) * 12
        renewable_benefit = np.sum(config[:, 1]) * -6
        grid_penalty = np.random.rand() * 8
        delay_penalty = np.random.rand() * 6

        return capacity_cost + grid_penalty + delay_penalty + renewable_benefit

    def optimize(self):
        best_score = float('inf')
        best_config = None

        for _ in range(40):
            config = np.zeros((self.n_stations, 2))

            for i in range(self.n_stations):
                config[i, 0] = np.random.randint(1, 12)  # capacity
                config[i, 1] = np.random.rand()          # renewable %

            score = self.evaluate(config)

            if score < best_score:
                best_score = score
                best_config = config

        return best_config

# ==========================================================
# 5. MARIO-EV MAIN FRAMEWORK
# ==========================================================
class MARIO_EV:
    def __init__(self):
        self.env = MarioEVEnv()
        self.agent = MARIOAgent(state_dim=5, action_dim=5)
        self.optimizer = InfrastructureOptimizer()

    def train(self, episodes=60):
        for ep in range(episodes):

            # Upper-level optimization every 10 episodes
            if ep % 10 == 0:
                config = self.optimizer.optimize()
                print(f"\nEpisode {ep}: Optimal Infrastructure Config:\n{config}")

            states = self.env.reset()
            total_reward = 0

            for step in range(60):
                actions = [self.agent.act(states[i]) for i in range(len(states))]

                next_states, rewards, done = self.env.step(actions)

                # store experiences
                for i in range(len(states)):
                    self.agent.store((states[i], actions[i],
                                      rewards[i], next_states[i], done))

                self.agent.train()

                states = next_states
                total_reward += sum(rewards)

                if done:
                    break

            print(f"Episode {ep} | Total Reward: {total_reward:.3f}")

# ==========================================================
# 6. RUN MODEL
# ==========================================================
if __name__ == "__main__":
    model = MARIO_EV()
    model.train(episodes=50)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Load CSV
# -----------------------------
csv_path = "/content/drive/MyDrive/Colab Notebooks/EV_Charging_Infrastructure_Datasetfinal (2).csv"
df = pd.read_csv(csv_path)

# -----------------------------
# Total nodes
# -----------------------------
total_nodes = len(df)
print("Total nodes available in dataset:", total_nodes)

# -----------------------------
# User node input
# -----------------------------
user_nodes = int(input("Enter number of nodes to display: "))

if user_nodes > total_nodes:

    print("\n⚠ POPUP MESSAGE")
    print("Only", total_nodes, "nodes available in dataset.")
    print("Please enter value <=", total_nodes)

else:

    df = df.head(user_nodes)

    # -----------------------------
    # Node size
    # -----------------------------
    df['Node_Size'] = df['Battery_Capacity_kWh'] * 6

    # -----------------------------
    # Vehicle Types
    # -----------------------------
    if 'Vehicle_Type' not in df.columns:
        vehicle_types = ['Car','Bus','Van','Bike','Auto']
        df['Vehicle_Type'] = np.random.choice(vehicle_types, size=len(df))

    # -----------------------------
    # Color Map
    # -----------------------------
    color_map = {
        'Car':'red',
        'Bus':'green',
        'Van':'blue',
        'Bike':'yellow',
        'Auto':'pink'
    }

    df['Color'] = df['Vehicle_Type'].map(color_map)

    # -----------------------------
    # Destination selection (6 nodes)
    # -----------------------------
    np.random.seed(10)
    destination_nodes = np.random.choice(df.index, 6, replace=False)

    df['Node_Type'] = 'Source'
    df.loc[destination_nodes, 'Node_Type'] = 'Destination'

    # -----------------------------
    # Node positions
    # -----------------------------
    grid_size = int(np.ceil(np.sqrt(len(df))))

    x_positions = np.linspace(10,200,grid_size)
    y_positions = np.linspace(10,200,grid_size)

    xx,yy = np.meshgrid(x_positions,y_positions)

    xx = xx.flatten()[:len(df)]
    yy = yy.flatten()[:len(df)]

    np.random.seed(42)

    df['Node_X'] = xx + np.random.uniform(-3,3,len(df))
    df['Node_Y'] = yy + np.random.uniform(-3,3,len(df))

    # -----------------------------
    # Plot
    # -----------------------------
    plt.figure(figsize=(16,12))

    source = df[df['Node_Type']=="Source"]
    dest = df[df['Node_Type']=="Destination"]

    # Plot source nodes
    plt.scatter(
        source['Node_X'],
        source['Node_Y'],
        s=source['Node_Size'],
        c=source['Color'],
        edgecolors='black'
    )

    # Plot destination nodes
    plt.scatter(
        dest['Node_X'],
        dest['Node_Y'],
        s=dest['Node_Size']*2,
        color='black',
        marker='*',
        edgecolors='black',
        label='Destination Node'
    )

    # -----------------------------
    # Connect each source to nearest destination
    # -----------------------------
    for i, s in source.iterrows():

        distances = np.sqrt(
            (dest['Node_X'] - s['Node_X'])**2 +
            (dest['Node_Y'] - s['Node_Y'])**2
        )

        nearest_dest = dest.iloc[np.argmin(distances)]

        plt.plot(
            [s['Node_X'], nearest_dest['Node_X']],
            [s['Node_Y'], nearest_dest['Node_Y']],
            color='gray',
            linewidth=0.8,
            alpha=0.6
        )

    # -----------------------------
    # Titles
    # -----------------------------
    plt.title("EV Network: Vehicle Nodes Connected to Charging Stations",
              fontsize=22,fontweight='bold')

    plt.xlabel("X Coordinate",fontsize=18,fontweight='bold')
    plt.ylabel("Y Coordinate",fontsize=18,fontweight='bold')

    # -----------------------------
    # Legend
    # -----------------------------
    for vehicle, color in color_map.items():
        plt.scatter([], [], c=color, label=vehicle)

    plt.scatter([], [], c='black', marker='*', label='Destination Node')

    plt.legend(
        title="Vehicle Types",
        title_fontsize=20,
        fontsize=16,
        markerscale=2,
        bbox_to_anchor=(1.05,0.5),
        loc='center left',
        frameon=True,
        edgecolor='black',
        borderpad=2
    )

    plt.tight_layout()
    plt.show()
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
import random

# ==========================================================
# 1. ENVIRONMENT (Transportation + Energy + Uncertainty)
# ==========================================================
class SmartEVEnv:
    def __init__(self, n_agents=5, n_stations=4):
        self.n_agents = n_agents
        self.n_stations = n_stations

        # State per agent: [SOC, traffic, queue, price, renewable]
        self.state_dim = 5
        self.action_dim = n_stations

    def reset(self):
        self.states = np.random.rand(self.n_agents, self.state_dim)
        return self.states

    def step(self, actions):
        next_states = []
        rewards = []

        # stochastic global variables
        renewable = np.clip(np.random.normal(0.5, 0.2), 0, 1)
        grid_load = np.random.uniform(0.3, 0.9)

        for i in range(self.n_agents):
            soc, traffic, queue, price, _ = self.states[i]

            # stochastic updates
            traffic = np.clip(traffic + np.random.normal(0, 0.1), 0, 1)
            queue = np.clip(queue + np.random.normal(0, 0.1), 0, 1)
            price = np.clip(price + np.random.normal(0, 0.05), 0, 1)

            # reward function (multi-objective)
            travel_cost = traffic
            wait_cost = queue
            energy_cost = price * (1 - renewable)
            grid_penalty = grid_load

            reward = -(0.3 * travel_cost +
                       0.25 * wait_cost +
                       0.25 * energy_cost +
                       0.2 * grid_penalty)

            # update SOC
            soc = np.clip(soc - 0.1 + renewable * 0.05, 0, 1)

            next_states.append([soc, traffic, queue, price, renewable])
            rewards.append(reward)

        self.states = np.array(next_states)
        done = np.any(self.states[:, 0] < 0.1)

        return self.states, rewards, done

# ==========================================================
# 2. SHARED POLICY NETWORK (Multi-Agent RL)
# ==========================================================
class PolicyNet(nn.Module):
    def __init__(self, state_dim, action_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, action_dim)
        )

    def forward(self, x):
        return self.net(x)


# ==========================================================
# 3. MULTI-AGENT RL (Centralized Training)
# ==========================================================
class MARLAgent:
    def __init__(self, state_dim, action_dim):
        self.model = PolicyNet(state_dim, action_dim)
        self.optimizer = optim.Adam(self.model.parameters(), lr=0.001)

        self.gamma = 0.95
        self.epsilon = 1.0

    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, 3)

        state = torch.FloatTensor(state)
        q_values = self.model(state)
        return torch.argmax(q_values).item()

    def train(self, states, actions, rewards, next_states, done):
        loss_total = 0

        for i in range(len(states)):
            state = torch.FloatTensor(states[i])
            next_state = torch.FloatTensor(next_states[i])

            q_values = self.model(state)
            target = q_values.clone().detach()

            if done:
                target[actions[i]] = rewards[i]
            else:
                target[actions[i]] = rewards[i] + self.gamma * torch.max(self.model(next_state)).item()

            loss = nn.MSELoss()(q_values, target)
            loss_total += loss

        self.optimizer.zero_grad()
        loss_total.backward()
        self.optimizer.step()

        self.epsilon = max(0.1, self.epsilon * 0.995)

# ==========================================================
# 4. UPPER-LEVEL ENERGY + INFRASTRUCTURE OPTIMIZATION
# ==========================================================
class EnergyOptimizer:
    def __init__(self, n_stations=4):
        self.n_stations = n_stations

    def evaluate(self, config):
        """
        config = [capacity, renewable_ratio]
        """
        capacity_cost = np.sum(config[:, 0]) * 10
        renewable_bonus = np.sum(config[:, 1]) * -5
        grid_penalty = np.random.rand() * 10

        return capacity_cost + grid_penalty + renewable_bonus

    def optimize(self):
        best_score = float('inf')
        best_config = None

        for _ in range(30):
            config = np.zeros((self.n_stations, 2))

            for i in range(self.n_stations):
                config[i, 0] = np.random.randint(1, 10)     # capacity
                config[i, 1] = np.random.rand()             # renewable %

            score = self.evaluate(config)

            if score < best_score:
                best_score = score
                best_config = config

        return best_config

# ==========================================================
# 5. SMaRT-EV MAIN FRAMEWORK
# ==========================================================
class SmartEVFramework:
    def __init__(self):
        self.env = SmartEVEnv()
        self.agent = MARLAgent(state_dim=5, action_dim=4)
        self.energy_opt = EnergyOptimizer()

    def train(self, episodes=50):
        for ep in range(episodes):

            # Upper-level optimization (every 10 episodes)
            if ep % 10 == 0:
                config = self.energy_opt.optimize()
                print(f"\nEpisode {ep}: Optimal Energy Config:\n{config}")

            states = self.env.reset()
            total_reward = 0

            for step in range(50):
                actions = [self.agent.act(states[i]) for i in range(len(states))]

                next_states, rewards, done = self.env.step(actions)

                self.agent.train(states, actions, rewards, next_states, done)

                states = next_states
                total_reward += sum(rewards)

                if done:
                    break

            print(f"Episode {ep} | Total Reward: {total_reward:.3f}")

# ==========================================================
# 6. RUN MODEL
# ==========================================================
if __name__ == "__main__":
    model = SmartEVFramework()
    model.train(episodes=50)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, RegularPolygon

# -----------------------------
# Function: distance from point to line
# -----------------------------
def point_line_distance(px, py, x1, y1, x2, y2):

    line_mag = np.sqrt((x2-x1)**2 + (y2-y1)**2)

    if line_mag < 1e-6:
        return np.sqrt((px-x1)**2 + (py-y1)**2)

    u = ((px-x1)*(x2-x1) + (py-y1)*(y2-y1)) / (line_mag**2)
    u = max(0, min(1, u))

    ix = x1 + u*(x2-x1)
    iy = y1 + u*(y2-y1)

    return np.sqrt((px-ix)**2 + (py-iy)**2)

# -----------------------------
# Load CSV
# -----------------------------
csv_path = "/content/drive/MyDrive/Colab Notebooks/EV_Charging_Infrastructure_Datasetfinal (2).csv"
df = pd.read_csv(csv_path)

total_nodes = len(df)
print("Total nodes available in dataset:", total_nodes)

user_nodes = int(input("Enter number of nodes to display: "))

if user_nodes > total_nodes:
    print("Only", total_nodes, "nodes available")

else:

    df = df.head(user_nodes)

    # -----------------------------
    # Node Size
    # -----------------------------
    df['Node_Size'] = df['Battery_Capacity_kWh'] * 6

    # -----------------------------
    # Vehicle Type
    # -----------------------------
    vehicle_types = ['Car','Bus','Van','Bike','Auto']
    df['Vehicle_Type'] = np.random.choice(vehicle_types, size=len(df))

    color_map = {
        'Car':'red',
        'Bus':'green',
        'Van':'blue',
        'Bike':'yellow',
        'Auto':'pink'
    }

    df['Color'] = df['Vehicle_Type'].map(color_map)

    # -----------------------------
    # Destination nodes
    # -----------------------------
    np.random.seed(10)
    destination_nodes = np.random.choice(df.index, 6, replace=False)

    df['Node_Type'] = 'Source'
    df.loc[destination_nodes, 'Node_Type'] = 'Destination'

    # -----------------------------
    # Charging Stations
    # -----------------------------
    charging_station_count = 5
    charging_nodes = np.random.choice(df.index, charging_station_count, replace=False)

    df.loc[charging_nodes, 'Node_Type'] = 'Charging'

    # -----------------------------
    # Node positions
    # -----------------------------
    grid_size = int(np.ceil(np.sqrt(len(df))))

    x_positions = np.linspace(10,200,grid_size)
    y_positions = np.linspace(10,200,grid_size)

    xx,yy = np.meshgrid(x_positions,y_positions)

    df['Node_X'] = xx.flatten()[:len(df)] + np.random.uniform(-3,3,len(df))
    df['Node_Y'] = yy.flatten()[:len(df)] + np.random.uniform(-3,3,len(df))

    # -----------------------------
    # Plot
    # -----------------------------
    fig, ax = plt.subplots(figsize=(16,12))

    source = df[df['Node_Type']=="Source"]
    dest = df[df['Node_Type']=="Destination"]
    charging = df[df['Node_Type']=="Charging"]

    # Source nodes
    ax.scatter(source['Node_X'], source['Node_Y'],
               s=source['Node_Size'],
               c=source['Color'],
               edgecolors='black')

    # Destination nodes
    ax.scatter(dest['Node_X'], dest['Node_Y'],
               s=dest['Node_Size']*2,
               color='black',
               marker='*')

    # Charging stations
    ax.scatter(charging['Node_X'], charging['Node_Y'],
               s=charging['Node_Size']*2,
               color='cyan',
               marker='s',
               edgecolors='black')

    # -----------------------------
    # Connect Source → Charging
    # -----------------------------
    lines = []

    for i, s in source.iterrows():

        distances = np.sqrt(
            (charging['Node_X']-s['Node_X'])**2 +
            (charging['Node_Y']-s['Node_Y'])**2
        )

        nearest_charging = charging.iloc[np.argmin(distances)]

        x1,y1 = s['Node_X'], s['Node_Y']
        x2,y2 = nearest_charging['Node_X'], nearest_charging['Node_Y']

        ax.plot([x1,x2],[y1,y2],
                color='gray',
                linewidth=0.8)

        lines.append((x1,y1,x2,y2))

    # -----------------------------
    # Connect Charging → Destination
    # -----------------------------
    for i, c in charging.iterrows():

        distances = np.sqrt(
            (dest['Node_X']-c['Node_X'])**2 +
            (dest['Node_Y']-c['Node_Y'])**2
        )

        nearest_dest = dest.iloc[np.argmin(distances)]

        x1,y1 = c['Node_X'], c['Node_Y']
        x2,y2 = nearest_dest['Node_X'], nearest_dest['Node_Y']

        ax.plot([x1,x2],[y1,y2],
                color='blue',
                linewidth=1.5)

        lines.append((x1,y1,x2,y2))

    # -----------------------------
    # Generate Safe Obstacles
    # -----------------------------
    shapes = ['square','circle','triangle','diamond']
    obstacle_size = 10
    obstacles = []

    while len(obstacles) < 10:

        x = np.random.uniform(20,180)
        y = np.random.uniform(20,180)

        safe = True

        for (x1,y1,x2,y2) in lines:

            d = point_line_distance(x,y,x1,y1,x2,y2)

            if d < obstacle_size + 5:
                safe = False
                break

        if safe:
            obstacles.append((x,y))

    # -----------------------------
    # Draw Obstacles
    # -----------------------------
    for (x,y) in obstacles:

        shape = np.random.choice(shapes)

        if shape == 'square':
            ax.add_patch(patches.Rectangle((x,y),
                                           obstacle_size,
                                           obstacle_size,
                                           color='black'))

        elif shape == 'circle':
            ax.add_patch(Circle((x,y),
                                obstacle_size/2,
                                color='black'))

        elif shape == 'triangle':
            ax.add_patch(RegularPolygon((x,y),
                                        3,
                                        radius=obstacle_size/1.5,
                                        orientation=np.pi/2,
                                        color='black'))

        elif shape == 'diamond':
            ax.add_patch(RegularPolygon((x,y),
                                        4,
                                        radius=obstacle_size/1.3,
                                        orientation=np.pi/4,
                                        color='black'))

    # -----------------------------
    # Labels
    # -----------------------------
    plt.title("EV Network with Charging Stations and Obstacles",fontsize=20)
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")

    for vehicle,color in color_map.items():
        ax.scatter([],[],c=color,label=vehicle)

    ax.scatter([],[],c='black',marker='*',label='Destination Node')
    ax.scatter([],[],c='cyan',marker='s',label='Charging Station')

    ax.scatter([],[],c='black',marker='s',label='Square Obstacle')
    ax.scatter([],[],c='black',marker='o',label='Circle Obstacle')
    ax.scatter([],[],c='black',marker='^',label='Triangle Obstacle')
    ax.scatter([],[],c='black',marker='D',label='Diamond Obstacle')

    plt.legend(bbox_to_anchor=(1.05,0.5),loc='center left',fontsize=14)

    plt.tight_layout()
    plt.show()