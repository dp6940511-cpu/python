#include<iostream.h>
#include<conio.h>
void main()
{
	char str[100];
	int i = 0;
	clrscr();

	cout<<"Enter a string: ";
	cin>>str;

	while(str[i]!=NULL)
	{
		i++;
	}

	cout<<"Length of string = "<<i;

	getch();
}