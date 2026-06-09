from agents.remy import Remy
from models.docker_model import DockerModel

def main():
    model = DockerModel(model_name='docker.io/qwen3.5:4B-UD-Q4_K_XL')
    agent = Remy(model)

    print('Remy is running. Type "exit" to quit')

    while True:
        user_input = input('You: ')

        if user_input in {'exit', 'quit'}:
            break

        response = agent.chat(user_input)
        print(f'Remy: {response}')

if __name__ == '__main__':
    main()