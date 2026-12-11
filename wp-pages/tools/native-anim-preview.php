<?php
/*
 * Native previews: switch the scroll fade-ins on the Company and Services
 * preview pages (company-native-preview, services-native-preview) to
 * Elementor's own Entrance Animations, so they are visible and editable in the
 * editor (Advanced > Motion Effects), and add the shared motion tuning to the
 * native CSS block. Only the two preview pages and the native CSS block at the
 * end of site-fixes.css change; the live Company (75) and Services (76) pages
 * are NOT touched. Files sha1-checked; backup first.
 */
$base = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/b61f6038d643d29250aa2565ef29768bc5f39507/wp-pages/';
$want = array(
	'company-native/data.json'            => '12afb8cd874f1dc34a3c397723c9806afba3c3eb',
	'services-native/data.json'           => '2d8853789552319e606c371ac61e20c3eeb98332',
	'company-native/company-native.css'   => 'b15e6d04709e1999656c1b2b364767226ead3866',
	'services-native/services-native.css' => '521dadd3509f279fb11250380fc15506bc474f13',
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
$pages = array( 'company-native-preview' => 'company-native/data.json', 'services-native-preview' => 'services-native/data.json' );
$ids   = array();
foreach ( $pages as $slug => $f ) {
	$pg = get_page_by_path( $slug );
	if ( ! $pg ) {
		echo "ABORT: preview page $slug not found\n";
		return;
	}
	$ids[ $slug ] = $pg->ID;
}
$cssf = get_stylesheet_directory() . '/assets/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css';
$css  = file_get_contents( $cssf );
$mark = '/* ===== Company page – native Elementor build (Dec 2026) =====';
$p    = strpos( $css, $mark );
if ( false === $p || false === strpos( $css, 'Services page – native Elementor build' ) ) {
	echo "ABORT: site-fixes.css has no Company/Services native block\n";
	return;
}
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/ausvac-zzzzzzzzzzzzzzzzzzzzzzzzzzz-site-fixes.css', $css );
foreach ( $ids as $slug => $id ) {
	file_put_contents( $bk . "/$slug-elementor-data.json", get_post_meta( $id, '_elementor_data', true ) );
}
$css = rtrim( substr( $css, 0, $p ) );
file_put_contents( $cssf, $css . "\n" . rtrim( $got['company-native/company-native.css'], "\n" ) . "\n" . $got['services-native/services-native.css'] );
foreach ( $ids as $slug => $id ) {
	update_post_meta( $id, '_elementor_data', wp_slash( $got[ $pages[ $slug ] ] ) );
	echo "updated $slug (id $id): " . get_permalink( $id ) . "\n";
}
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\ndone\n";
