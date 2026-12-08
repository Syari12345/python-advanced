class Sport:
    def __init__(self, name,no_players,minutes):
        self.name=name
        self.no_players = no_players
        self.minutes = minutes


    def decrease_no_player(self,no_to_decrease):
        if self.no_players>no_to_decrease:
            if self.minutes>60:
                self.no_players-=no_to_decrease
            else:
                print("The minutes of the game should be less of equal to 60")
        else:
            print("The number you have provided is lager than actual number of players")
            self.no_players-=1


class Foolball(Sport):
    def __init__(self, name ,no_players,minutes,host_team,away_team):
        super().__init__( name,no_players,minutes)
        self.__host_team=host_team
        self.__away_team=away_team


    def __foul_commited(self):
        print("Red cart")


    def __getattr__(self, item)->str:
        if item=="host_team":
            return self.__host_team
        elif items=="away_team":
            return self.__away_team
        else:
            return "No attributes found"

    def __setattr__(self, key, value):
        if key == "host_team":
            object.__setattr__(self,'_Football__host_team',value)
        elif key =="away team":
            object.__setattr__(self, '_Football__away_team', value)
        else: object.__setattr__(self, key, value)



    @property
    def score(self):
        return f"{self.__host_team} 3 - 1 {self.__away_team}"


f1=Foolball('Football',22,90,'Inter','Juventus')
f1.__setattr__('host_team','Milan')
print(f1.__getattr__('host_team'))
print(f1.score)


