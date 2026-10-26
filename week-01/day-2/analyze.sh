

echo " 1. Total number of lines "

wc -l < server.log

echo " 2. Count of each log level (descending) "

grep -oE '\b(INFO|WARNING|ERROR|DEBUG|CRITICAL)\b' server.log  | sort | uniq -c | sort -rn


echo "3. All ERROR lines with line numbers "

grep -n 'ERROR' server.log

echo " 4. WARNING and ERROR lines saved to problems.txt "

grep -E 'WARNING|ERROR' server.log > problems.txt

cat problems.txt

echo "5. User with the highest frequency "

grep -oE 'user=[^[:space:]]+' server.log  | sort | uniq -c | sort -rn | head -n 1