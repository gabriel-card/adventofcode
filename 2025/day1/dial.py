from dataclasses import dataclass


MAX_POS = 100
MIN_POS = 0


@dataclass
class Dial:
    pos: int = 50
    pos_zero_hits: int = 0

    def _turn_left(self, amount: int) -> int:
        new_pos = self.pos - amount

        if new_pos >= MIN_POS and new_pos < MAX_POS:
            if new_pos == 0:
                self.pos_zero_hits += 1

            return new_pos
        
        if new_pos < MIN_POS:
            new_pos = abs(new_pos)
            if new_pos < MAX_POS and self.pos != 0:
                self.pos_zero_hits += 1
                
                return MAX_POS - new_pos
            
            self.pos_zero_hits += amount//MAX_POS

            mod = new_pos % MAX_POS

            if mod == 0:

                self.pos_zero_hits += 1
                return 0

            return MAX_POS - mod
    
    def _turn_right(self, amount: int) -> int:
        new_pos = self.pos + amount
            
        if new_pos < MAX_POS and new_pos >= MIN_POS:
            if new_pos == 0:
                self.pos_zero_hits += 1

            return new_pos
        
        if new_pos >= MAX_POS:
            self.pos_zero_hits += new_pos//MAX_POS

            return new_pos % MAX_POS


    def turn(self, cmd: str) -> int:
        direction, amount = cmd[:1], int(cmd[1:])
        
        if direction == "L":
            result = self._turn_left(amount)
            
        elif direction == "R":
            result = self._turn_right(amount)
        
        assert result < MAX_POS
        assert result >= MIN_POS
        self.pos = result

        # if self.pos == 0:
        #     self.pos_zero_hits += 1

        return self.pos


def main():
    dial = Dial()

    with open("dial_input") as f:
        for line in f:
            if line.strip():
                dial.turn(line.strip())


    print(f"zero hits: {dial.pos_zero_hits}")
    print(f"final pos: {dial.pos}")

if __name__ == '__main__':
    main()

# full: 6295