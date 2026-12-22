#include<iostream.h>
#include<conio.h>

void main()
{
    	int a[50], b[50], c[100];
    	int n1, n2, i, j, temp, n;

    	clrscr();

    	cout<<"Enter size of first array: ";
    	cin>>n1;

    	cout<<"Enter elements of first array:\n";
    	for(i=0; i<n1; i++)
	{
        		cin>>a[i];
	}
    	cout<<"Enter size of second array: ";
   	cin>>n2;

    	cout<<"Enter elements of second array:\n";
    	for(i=0; i<n2; i++)
	{	
        		cin>>b[i];
	}
    	for(i=0; i<n1; i++)
	{
        		c[i] = a[i];
	}
    	for(i=0; i<n2; i++)
	{	
        		c[n1+i] = b[i];
	}
    	n = n1 + n2;

   	for(i=0; i<n-1; i++)
    	{
        		for(j=i+1; j<n; j++)
        		{
            			if(c[i] > c[j])
            			{
                				temp = c[i];
                				c[i] = c[j];
                				c[j] = temp;
            			}
        		}
    	}

   	 cout<<"\nMerged and Sorted Array:\n";
    	for(i=0; i<n; i++)
	{
        		cout<<c[i]<<" ";
	}
getch();
}