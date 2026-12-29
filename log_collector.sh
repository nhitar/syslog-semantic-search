mkdir -p logs output
cp /var/log/syslog logs/syslog
cp /var/log/kern.log logs/kern.log
cp /var/log/dmesg logs/dmesg

touch output/templates output/embeddings output/cosine_matrix
chmod 766 output/templates output/embeddings output/cosine_matrix
