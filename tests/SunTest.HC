//Run in TempleOS (QEMU) from the test CD:  #include "T:/SunTest.HC";   Uses only C:/Home, C:/Sunshine and C:/Temple (fake, removed at the end).
#exe {Drv(*Fs->last_cc->lex_include_stk->full_name);};
U8 *sun_cd=MStrPrint("%C:",Drv2Let);
#include "/Sunshine"
U8 *res=StrNew("");
U0 R(Bool ok,U8 *name)
{
  U8 *w="FAIL",*t;
  if (ok)
    w="PASS";
  t=MStrPrint("%sSUN-TEST %s %s\n",res,w,name);
  Free(res);
  res=t;
}
U0 Put(U8 *name,U8 *text)
{
  SunMkDirs(name);
  FileWrite(name,text,StrLen(text));
}
Bool Is(U8 *name,U8 *text)
{
  I64 n=0;
  U8 *b;
  Bool ok=FALSE;
  if (SunIsFile(name)) {
    b=FileRead(name,&n);
    ok=n==StrLen(text) && !MemCmp(b,text,n);
    Free(b);
  }
  return ok;
}
U0 SunSuite()
{
  I64 bad;
  U8 *p;
  DelTree("C:/Sunshine");
  DelTree("C:/Temple");
  //doctor on the stock system
  bad=SunDoctor;
  R(bad==0,"doctor clean on stock TempleOS");
  //doctor sees a broken conversion
  Put("C:/Temple/Done","ok\n");
  Put("C:/Temple/Undo.HC","TempleRestore(\"C:/Temple/Backup/Gone.HC\",\"C:/Home/Gone.HC\");\n");
  bad=SunDoctor;
  R(bad==1,"doctor reports a missing undo backup");
  Put("C:/Temple/Backup/Gone.HC","x");
  bad=SunDoctor;
  R(bad==0,"doctor clean once the backup exists");
  DelTree("C:/Temple");
  Put("C:/Temple/Undo.HC","//half\n");
  bad=SunDoctor;
  R(bad==1,"doctor reports a half-way conversion");
  DelTree("C:/Temple");
  //backup and restore
  Put("C:/Home/SunProbe/Hello.TXT","hello");
  Sunshine("backup");
  R(Is("C:/Sunshine/Backup/1/Home/SunProbe/Hello.TXT","hello"),"backup copies a file");
  Sunshine("backup");
  R(SunIsDir("C:/Sunshine/Backup/2"),"second backup gets number 2");
  Sunshine("backup list");
  Sunshine("backup restore 1");
  R(Is("C:/Home/Restored-1/SunProbe/Hello.TXT","hello"),"restore puts the file in Restored-1");
  Sunshine("backup restore 1");
  R(Is("C:/Home/SunProbe/Hello.TXT","hello"),"restore twice overwrites nothing");
  Sunshine("backup restore 99");
  R(!SunIsDir("C:/Home/Restored-99"),"restore of a missing backup does nothing");
  //update from the CD (Files.TXT lists /Sunshine/Probe.TXT, payload "v1")
  Sunshine("update");
  R(!SunIsFile("C:/Sunshine/Probe.TXT"),"update without run changes nothing");
  Sunshine("update run");
  R(Is("C:/Sunshine/Probe.TXT","v1"),"update run installs a new file");
  Put("C:/Sunshine/Probe.TXT","edited");
  Sunshine("update run");
  R(Is("C:/Sunshine/Probe.TXT","v1"),"update run replaces a changed file");
  p=MStrPrint("C:/Sunshine/Backup/%d/Files/Sunshine/Probe.TXT",SunNext(SUN_BAK)-1);
  R(Is(p,"edited"),"the replaced file is in the update backup");
  Free(p);
  Sunshine("update");
  Sunshine("bogus");
  //clean up
  DelTree("C:/Sunshine");
  DelTree("C:/Home/SunProbe");
  DelTree("C:/Home/Restored-1");
  DocClear;
  "\n%s",res;
  "SUN-TEST DONE\n";
}
SunSuite;
