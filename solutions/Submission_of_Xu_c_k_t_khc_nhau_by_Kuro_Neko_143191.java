/**
 * Problem: Submission of Xâu có ký tự khác nhau by Kuro_Neko
 * Submission ID: 143191
 * Language: Java
 * User: Kuro_Neko
 */

import java.util.Scanner;

public class iLoveAsaka{
    public static void main(String [] args){
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int [] a = new int [266];
        for (int i =0;i<s.length();++i){
            ++a[s.charAt(i)];
        }
        for (int i=0;i<266;++i){
            if (a[i]>=2){
                System.out.println("no");
                return;
            }
        }
        System.out.println("yes");

    }

}

