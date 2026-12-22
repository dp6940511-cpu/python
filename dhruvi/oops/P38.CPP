#include<iostream.h>
#include<conio.h>
#include<string.h>

char s[20];

void palindrome(int i, int j)
{
    	if(i >= j)
    	{
        	cout<<"Palindrome";
        	return;
    	}

    	if(s[i] != s[j])
    	{
        	cout<<"Not Palindrome";
        	return;
    	}

    	palindrome(i+1, j-1);
}

void main()
{
    	clrscr();

    	cout<<"Enter String: ";
    	cin>>s;

    	palindrome(0, strlen(s)-1);

getch();
}