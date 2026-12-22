#include<iostream.h>
#include<conio.h>
class first
{
	public:
	int n,run,match,avg;
	char name[20];
	void get()
	{
		cout<<"No : ";
		cin>>n;
		cout<<"Name : ";
		cin>>name;
		cout<<"Total Run : ";
		cin>>run;
		cout<<"Total Match : ";
		cin>>match;
	}
	void cal()
	{
		avg=run/match;
	}
	void title()
	{
		cout<<"No\tName\tRun\tMatch\tAVG";
	}
	void disp()
	{
		cout<<"\n"<<n<<"\t"<<name<<"\t"<<run<<"\t"<<match<<"\t"<<avg;
	}
};
void main()
{
	int i,n1;
	clrscr();
	first f[100],f1;

	cout<<"N1 : ";
	cin>>n1;

	for(i=0;i<n1;i++)
	{
		f[i].get();
		f[i].cal();
	}
	f1.title();
	for(i=0;i<n1;i++)
	{
		f[i].disp();
	}

getch();
}