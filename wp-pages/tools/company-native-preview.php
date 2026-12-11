<?php
/*
 * Preview stage for the native Company page: creates (or updates) a separate,
 * unlinked page "company-native-preview" with the native Elementor build,
 * appends the scoped CSS (.av-native.av-page--company) to the site-fixes file
 * and updates ausvac-pages.js (plain "#cv-ru" links open the CV pop-ups;
 * av-reveal / av-reveal-img / av-parallax classes drive the animations).
 * The live Company page (75) is NOT touched. Files sha1-checked; backups first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/0ba3852ae0d8f91edf72a83207a04a1cf97cd793/wp-pages/';
$want = array(
	'company-native/data.json'          => 'd42d421055e9de46d81ab75e0d00464d637d3316',
	'company-native/company-native.css' => 'f500204f7fdc89e29156484d50b837692dc96b71',
	'theme/assets/ausvac-pages.js'      => '876d9800ee79156337a75973f96082f2f9b99d89',
);
$got = array();
foreach ( $want as $f => $sh ) {
	$r = wp_remote_get( $base . $f, array( 'timeout' => 60 ) );
	$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $b ) !== $sh ) {
		echo "ABORT: sha1 mismatch for $f\n";
		return;
	}
	$got[ $f ] = $b;
}
$dir  = get_stylesheet_directory() . '/assets/';
$jsf  = $dir . 'ausvac-pages.js';
$js   = file_get_contents( $jsf );
$jsok = in_array( sha1( $js ), array( '0a0eb282ab792969e4c93781bde0fb43ca58683e', '374f2766b160c30fa27c2b79bb521c1204e0b488' ), true );
if ( ! $jsok ) {
	echo 'ABORT: live ausvac-pages.js is not the expected version (' . sha1( $js ) . ")\n";
	return;
}
$cssf = $dir . 'ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
if ( false === strpos( $css, 'Contact page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Contact native block (generic .av-native rules missing)\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
file_put_contents( $bk . '/ausvac-pages.js', $js );
$mark = '/* ===== Company page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false !== $p ) {
	$css = rtrim( substr( $css, 0, $p ) );
}
file_put_contents( $cssf, rtrim( $css, "\n" ) . "\n" . $got['company-native/company-native.css'] );
file_put_contents( $jsf, $got['theme/assets/ausvac-pages.js'] );

$page = get_page_by_path( 'company-native-preview' );
$id   = $page ? $page->ID : wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Company (native preview)', 'post_name' => 'company-native-preview' ) );
if ( ! $id || is_wp_error( $id ) ) {
	echo "ABORT: could not create preview page\n";
	return;
}
update_post_meta( $id, '_elementor_edit_mode', 'builder' );
update_post_meta( $id, '_elementor_template_type', 'wp-page' );
update_post_meta( $id, '_wp_page_template', get_post_meta( 75, '_wp_page_template', true ) );
update_post_meta( $id, '_elementor_version', get_post_meta( 75, '_elementor_version', true ) );
$ps = get_post_meta( 75, '_elementor_page_settings', true );
if ( $ps ) {
	update_post_meta( $id, '_elementor_page_settings', $ps );
}
update_post_meta( $id, '_elementor_data', wp_slash( $got['company-native/data.json'] ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\npreview: " . get_permalink( $id ) . " (id $id)\ndone\n";
