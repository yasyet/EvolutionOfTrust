# Author: Yasin Holzenkämpfer
# Last-Modified: 01.02.2026

import random

# Description: Main module for agent-based simulation
class Agent:
    strategyOptions = ["Cooperate", "Defect", "Random", "TitForTat", "Grudger"]

    def __init__(self, strategy: int):
        self.strategy = strategy
        self.strategyString = Agent.strategyOptions[strategy]
        self.agentMemory = []
        self.score = 0

    def updateScore(self, points: int):
        self.score += points

    def getMove(self):
        if self.strategy == 0:
            return 0  # Cooperate
        elif self.strategy == 1:
            return 1  # Defect
        elif self.strategy == 2:
            return random.choice([0, 1])  # Random
        elif self.strategy == 3:
            if not self.agentMemory:
                return 0  # Cooperate on first move
            else:
                return self.agentMemory[-1]  # Mimic opponent's last move
        elif self.strategy == 4:
            if 1 in self.agentMemory:
                return 1  # Defect if opponent has defected before
            else:
                return 0  # Cooperate otherwise

    def __str__(self):
        return f"Agent(strategy={self.strategyString}, score={self.score})"
    
    def __repr__(self):
        return self.__str__()


# Create a table of agents based on the specified strategy distribution
def createAgentTable(agentTableSize: dict):
    agentList = []

    if len(agentTableSize) < 2:
        raise ValueError("agentTableSize must be at least 2")
    
    for strategy, amount in agentTableSize.items():
        for _ in range(amount):
           agentList.append(Agent(strategy))

    return agentList


# Play a single round between two agents
def playRound(agentA: Agent, agentB: Agent, payoffMatrix: list):
    # Get moves from both agents
    moveA = agentA.getMove()
    moveB = agentB.getMove()

    # Determine payoffs
    pointsA, pointsB = payoffMatrix[moveA][moveB]

    # Update scores
    agentA.updateScore(pointsA)
    agentB.updateScore(pointsB)
    
    # Update memories
    agentA.agentMemory.append(moveB)
    agentB.agentMemory.append(moveA)


# Selection mechanism to retain top-performing agents
# Kills off the lower-performing agents and replaces them with copies of the higher-performing ones
def selection(agentTable: list, retain_fraction=0.5):
    # Sort agents by score in descending order
    sorted_agents = sorted(agentTable, key=lambda agent: agent.score, reverse=True)
    len_sorted = len(sorted_agents)

    # Retain top fraction of agents and replace the rest
    retain_length = int(len_sorted * retain_fraction)
    retained_agents = sorted_agents[:retain_length]
    while len(retained_agents) < len(agentTable):
        parent = random.choice(retained_agents)
        child = Agent(parent.strategy)
        retained_agents.append(child)

    return retained_agents


# Placeholder for arena function
def arena(agentTable, payoffMatrix, rounds=5, epochs=1000):
    # Simulate multiple epochs (evolutionary cycles)
    for _epoch in range(epochs):
        # Simulate multiple rounds within each epoch
        for _round in range(rounds):
            # Each agent plays against every other agent
            for agent in agentTable:
                # Exclude self
                opponents = [a for a in agentTable if a != agent]

                for opponent in opponents:
                    playRound(agent, opponent, payoffMatrix)

            return agentTable

        # After each epoch, a simple selection mechanism is applied



def main():
    # Define agent distribution
    agentTableSize = {
        0: 5,  # Cooperate
        1: 5,  # Defect
        2: 5,  # Random
        3: 5,  # TitForTat
        4: 5,  # Grudger
    }
    agentTable = createAgentTable(agentTableSize)

    # Define payoff matrix
    # T > R > P > S
    payoffMatrix = [
        [[3, 3], [0, 5]],  # If both cooperate, both get 3; if A cooperates and B defects, A gets 0
        [[5, 0], [1, 1]],  # If A defects and B cooperates, A gets 5; if both defect, both get 1
    ]

    # Run the arena
    arena(agentTable, payoffMatrix)

if __name__ == "__main__":
    main()