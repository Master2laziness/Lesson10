import random

class Loto1:
    def __init__(self):
        self.ticket = list()
        self.stage = 1
        self.status = True
        # версия 1: для простой прверки указать диапозон мешка с цифрами 1-16, вместо 1-90
        #self.bag_numbers =list(range(1, 16))
        # версия 2: создается мешок около 20-ти номеров от 1до 89 и удаляются повторяющиеся номера
        self.bag_numbers = list(dict.fromkeys([random.randint(1, 89) for _ in range(20)]))

    def generate_numbers(self):
        unique_list = list()
        while len(unique_list) < 15:
            # для простой прверки указать диапозон билета с цифрами 1-15, вместо 1-89
            unique_list.append(random.randint(1, 89))
            # убираю повторяющиеся числа
            unique_list = list(dict.fromkeys(unique_list))

        self.ticket = unique_list
        return self.ticket

    def format_numbers_ticket(self, my_ticket):
        # добавляю 12 пустых ячеек
        unique_list = my_ticket
        for i in range(12):
            index = int(random.randint(0, 26))
            unique_list.insert(index,  " ")

        my_ticket = unique_list
        return my_ticket

    def next_number(self):
        # cчитаю номер текущего хода
        self.stage += 1
        if len(self.bag_numbers) != 0:
            # перемешиваю числа чтобы не было по порядку
            next = self.bag_numbers[random.randint(0, len(self.bag_numbers)-1)]
            self.bag_numbers.remove(next)
        else:
            next = self.bag_numbers
            print('Игра окончена')
        print('Выпавшее число: ', next)
        control_fake = True
        choise_user = input('Зачеркнуть цифру? (y / n): ')
        if choise_user == 'y':
            index = 0
            for x in self.ticket:
                index += 1
                if x == next:
                    self.ticket.insert(index, "-")
                    self.ticket.remove(x)
                    control_fake = False
        elif choise_user == 'n':
            # проверить не пропущено ли число игроком
            for x in self.ticket:
                if x == next:
                    print('Выпавшее число было в билете. Увы это проигрыш :(')
                    control_fake = True
                    self.status = False
                else:
                    control_fake = False
        # TODO усли криво букву ввел
        # elif choise_user != 'n' or choise_user != 'y':
        #     choise_user = input('Зачеркнуть цифру? (y / n): ')
        #     control_fake = False

        if control_fake == True:
            print('Вы не верно ответили :(')
            self.status = False

    def check_ticket(self, gamer_ticket):
        #Проверяет совпадения в билетах
        matches = 0
        for num in gamer_ticket:
            if num in self.bag_numbers:
                matches += 1
        return matches

if __name__ == "__main__":

#    setting_players = input("1. Одиночная игра. \n2. Игра с компьютером \n3. Игра двух компьютеров \nВыберите тип игры и введите цифру: ")

#    if setting_players == '1':
        loto_version_1 = Loto1()

        #создаю билет компьютера
        computer_ticket = loto_version_1.generate_numbers()
        computer_maches = loto_version_1.check_ticket(computer_ticket)
        #создаю билет человека
        user_ticket = loto_version_1.generate_numbers()
        user_maches = loto_version_1.check_ticket(user_ticket)
        #результат игры известен заранее
        if computer_maches == user_maches:
            total_result = "Одинаковое количество совпавших номеров "  + str(user_maches)
        elif computer_maches < user_maches:
            total_result = "Выиграл человек " + str(user_maches)
        elif computer_maches > user_maches:
            total_result = "Выиграл компьютер " + str(computer_maches)
        elif computer_maches == 0 and user_maches == 0:
            total_result = "Победили оба! Нет совпадений в билете"

        my_ticket = loto_version_1.format_numbers_ticket(user_ticket)
        #loto_version_1.next_number()
        while loto_version_1.status == True:
            if len(loto_version_1.bag_numbers)-1 == -1:
                loto_version_1.status = False
                print('Игра закончена, подводим итоги ... \n' + total_result)
                exit()
            else:
                #len(loto_version_1.bag_numbers)-1 != -1:
                #print(loto_version_1.bag_numbers)
                print('-' * 1, ' лотерейный билет ', '-' * 1)
                line1 = str('')
                line2 = str('')
                line3 = str('')
                for i in range(27):
                    if i <= 8:
                        line1 += str(my_ticket[i]) + str(" ")
                    elif i >= 9 and i <= 17:
                        line2 += str(my_ticket[i]) + str(" ")
                    elif i >= 18 and i <= 27:
                        line3 += str(my_ticket[i]) + str(" ")
                print(line1, '\n', line2, '\n', line3)
                print('-' * 22)
                print('Ход № ', loto_version_1.stage, ' осталось ходов', len(loto_version_1.bag_numbers)-1)

                #print(loto_version_1.bag_numbers)
                loto_version_1.next_number()

    # elif setting_players == '2':
    #     pass
    # elif setting_players == '3':
    #     pass