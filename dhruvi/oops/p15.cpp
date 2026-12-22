#include <iostream>
#include <string>
using namespace std;

int main()
{
    int choice;

    cout << "1. Check Number Palindrome" << endl;
    cout << "2. Check String Palindrome" << endl;
    cout << "Enter your choice: ";
    cin >> choice;

    if (choice == 1)
    {
        int num, temp, rev = 0, rem;

        cout << "Enter a number: ";
        cin >> num;

        temp = num;

        while (num != 0)
        {
            rem = num % 10;
            rev = rev * 10 + rem;
            num = num / 10;
        }

        if (temp == rev)
            cout << temp << " is a Palindrome Number.";
        else
            cout << temp << " is not a Palindrome Number.";
    }
    else if (choice == 2)
    {
        string str;
        bool flag = true;

        cout << "Enter a string: ";
        cin >> str;

        int n = str.length();

        for (int i = 0; i < n / 2; i++)
        {
            if (str[i] != str[n - i - 1])
            {
                flag = false;
                break;
            }
        }

        if (flag)
            cout << str << " is a Palindrome String.";
        else
            cout << str << " is not a Palindrome String.";
    }
    else
    {
        cout << "Invalid Choice!";
    }

getch();
}