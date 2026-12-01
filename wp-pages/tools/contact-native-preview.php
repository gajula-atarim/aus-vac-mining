<?php
/*
 * Preview stage for the native Contact page: creates (or updates) a separate,
 * unlinked page "contact-native-preview" with the native Elementor build, and
 * appends the scoped CSS (.av-native.av-page--contact) to the site-fixes file.
 * The live Contact page (78) is NOT touched. Files sha1-checked; backups first.
 */
$base  = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/babb5d4df107a8a4478144faa3d471259194583b/wp-pages/contact-native/';
$want  = array( 'data.json' => '433591aaa54b8731646494cef77e4f36afe3d952', 'contact-native.css' => '6121fa4f9cbb660ccf286e73ee15b275be6ddcba' );
$got   = array();
foreach ( $want as $f => $sh ) {
	$r = wp_remote_get( $base . $f, array( 'timeout' => 60 ) );
	$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $b ) !== $sh ) {
		echo "ABORT: sha1 mismatch for $f\n";
		return;
	}
	$got[ $f ] = $b;
}
$cssf = get_stylesheet_directory() . '/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
$bk   = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
$mark = '/* ===== Contact page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false !== $p ) {
	$css = rtrim( substr( $css, 0, $p ) );
}
file_put_contents( $cssf, rtrim( $css, "\n" ) . "\n" . $got['contact-native.css'] );

$page = get_page_by_path( 'contact-native-preview' );
$id   = $page ? $page->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Contact (native preview)', 'post_name' => 'contact-native-preview' ) );
if ( ! $id || is_wp_error( $id ) ) {
	echo "ABORT: could not create preview page\n";
	return;
}
update_post_meta( $id, '_elementor_edit_mode', 'builder' );
update_post_meta( $id, '_elementor_template_type', 'wp-page' );
update_post_meta( $id, '_wp_page_template', get_post_meta( 78, '_wp_page_template', true ) );
update_post_meta( $id, '_elementor_version', get_post_meta( 78, '_elementor_version', true ) );
$ps = get_post_meta( 78, '_elementor_page_settings', true );
if ( $ps ) {
	update_post_meta( $id, '_elementor_page_settings', $ps );
}
update_post_meta( $id, '_elementor_data', wp_slash( $got['data.json'] ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\npreview: " . get_permalink( $id ) . " (id $id)\ndone\n";
