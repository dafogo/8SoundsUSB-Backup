2 , /* 1. libflash device ID */
256 , /* 2. Page size */
2048 , /* 3. Number of pages */
3, /* 4. Address size */
8, /* 5. Clock divider */
0x9f , /* 6. RDID cmd */
0, /* 7. RDID dummy bytes */
3, /* 8. RDID data size in bytes */
0x1f8401 , /* 9. RDID manufacturer ID */
0xD8 , /* 10. SE cmd */
0, /* 11. SE full sector erase */
0x06 , /* 12. WREN cmd */
0x04 , /* 13. WRDI cmd */
PROT_TYPE_SECS , /* 14. Protection type */
{{0,0},{0x36,0x39}} , /* 15. SR protect and unprotect cmds */
0x02 , /* 16. PP cmd */
0x0b , /* 17. READ cmd */
1, /* 18. READ dummy bytes */
SECTOR_LAYOUT_IRREGULAR , /* 19. Sector layout */
{0,{11,{8,8,8,8,8,8,8,7,5,5,6}}} , /* 20. Sector sizes */
0x05 , /* 21. RDSR cmd */
0x01 , /* 22. WRSR cmd */
0x01 , /* 23. WIP bit mask */