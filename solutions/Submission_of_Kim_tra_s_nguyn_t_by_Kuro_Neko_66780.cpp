/**
 * Problem: Submission of Kiểm tra số nguyên tố by Kuro_Neko
 * Submission ID: 66780
 * Language: C++11
 * User: Kuro_Neko
 */

#include <iostream>

bool is_prime(int n) {
  if (n <= 1) {
    return false;
  } else if (n <= 3) {
    return true;
  } else if (n % 2 == 0 || n % 3 == 0) {
    return false;
  }

  int i = 5;
  int w = 2;

  while (i * i <= n) {
    if (n % i == 0) {
      return false;
    }

    i += w;
    w = 6 - w;
  }

  return true;
}

int main() {
  int input;
  std::cin >> input;

  if (is_prime(input)) {
    std::cout << "Yes" << std::endl;
  } else {
    std::cout << "No" << std::endl;
  }

  return 0;
}

