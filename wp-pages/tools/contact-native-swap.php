<?php
/*
 * Swap: the live Contact page (78) gets the native Elementor build (the same
 * data.json shown on /contact-native-preview/). The old HTML version is backed
 * up first; the page must still be the old two-HTML-widget build. The preview
 * page is then deleted. The scoped CSS is already in the theme.
 */
$u = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/babb5d4df107a8a4478144faa3d471259194583b/wp-pages/contact-native/data.json';
$r = wp_remote_get( $u, array( 'timeout' => 60 ) );
$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
if ( sha1( $b ) !== '433591aaa54b8731646494cef77e4f36afe3d952' ) {
	echo "ABORT: data sha1 mismatch\n";
	return;
}
$raw = get_post_meta( 78, '_elementor_data', true );
$old = json_decode( $raw, true );
$ids = array();
foreach ( (array) $old[0]['elements'] as $el ) {
	$ids[] = $el['id'];
}
if ( array( '4efa6bd', 'c07d3aa' ) !== $ids ) {
	echo 'ABORT: Contact page is not the expected old build (' . implode( ',', $ids ) . ")\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/elementor-78.json', $raw );
update_post_meta( 78, '_elementor_data', wp_slash( $b ) );
$pv = get_page_by_path( 'contact-native-preview' );
if ( $pv ) {
	wp_delete_post( $pv->ID, true );
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\ncontact: native build live\npreview removed: " . ( $pv ? 'yes' : 'not found' ) . "\ndone\n";
