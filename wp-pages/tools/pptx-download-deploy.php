<?php
/*
 * One-off deploy: Kris's PowerPoint (with its built-in Excel calculations)
 * becomes the presentation download on Services instead of the PDF.
 * The .pptx and spec.json are pinned to a commit and sha1-checked; every edit
 * must match its exact count before anything is written. Backups first.
 * Stable file name: a newer version can replace it later without link changes.
 */
$base  = 'https://raw.githubusercontent.com/gajula-atarim/aus-vac-mining/99fd3b2d041fac2ddb15068f82e2ed01576d37a3/wp-pages/';
$files = array(
	'pptx' => array( 'assets/docs/ausvac-mine-floor-material-recovery-presentation.pptx', '8623388962f96ab0761cacb012c77192355516ba' ),
	'spec' => array( 'pptx-download/spec.json', '5528048d5fc816a3e996b6b557a1868e278f7f6d' ),
);
$got = array();
foreach ( $files as $k => $f ) {
	$r = wp_remote_get( $base . $f[0], array( 'timeout' => 90 ) );
	$b = is_wp_error( $r ) ? '' : wp_remote_retrieve_body( $r );
	if ( sha1( $b ) !== $f[1] ) {
		echo "ABORT: sha1 mismatch for {$f[0]}\n";
		return;
	}
	$got[ $k ] = $b;
}
$spec  = json_decode( $got['spec'], true );
$edits = $spec['posts']['76'];
$raw   = get_post_meta( 76, '_elementor_data', true );
$d     = json_decode( $raw, true );
$seen  = array();
$err   = '';
$walk  = function ( &$els ) use ( &$walk, $edits, &$seen, &$err ) {
	foreach ( $els as &$el ) {
		foreach ( $edits as $i => $e ) {
			if ( $el['id'] === $e['el'] ) {
				$el['settings']['html'] = str_replace( $e['old'], $e['new'], $el['settings']['html'], $n );
				if ( $n !== $e['n'] ) {
					$err .= "{$e['el']} edit $i matched $n of {$e['n']}\n";
				}
				$seen[ $i ] = true;
			}
		}
		if ( ! empty( $el['elements'] ) ) {
			$walk( $el['elements'] );
		}
	}
};
$walk( $d );
if ( $err || count( $seen ) !== count( $edits ) ) {
	echo "ABORT: post 76\n$err" . 'edits reached: ' . count( $seen ) . ' of ' . count( $edits ) . "\n";
	return;
}

// Upload the PowerPoint to wp-content/uploads/ausvac-docs/ (Media Library entry too).
$up   = wp_upload_dir();
$name = 'ausvac-mine-floor-material-recovery-presentation.pptx';
$dir  = trailingslashit( $up['basedir'] ) . 'ausvac-docs';
wp_mkdir_p( $dir );
$bk = WP_CONTENT_DIR . '/ausvac-backup-' . gmdate( 'Ymd-His' );
wp_mkdir_p( $bk );
file_put_contents( $bk . '/elementor-76.json', $raw );
if ( file_exists( $dir . '/' . $name ) ) {
	copy( $dir . '/' . $name, $bk . '/' . $name );
}
file_put_contents( $dir . '/' . $name, $got['pptx'] );
$existing = get_posts( array( 'post_type' => 'attachment', 'meta_key' => '_wp_attached_file', 'meta_value' => 'ausvac-docs/' . $name, 'numberposts' => 1, 'fields' => 'ids' ) );
if ( ! $existing ) {
	$id = wp_insert_attachment( array( 'post_mime_type' => 'application/vnd.openxmlformats-officedocument.presentationml.presentation', 'post_title' => 'Mine Floor Material Recovery Should Become Part of Life of Mine Plan (PowerPoint)', 'post_status' => 'inherit' ), $dir . '/' . $name );
	update_post_meta( $id, '_wp_attached_file', 'ausvac-docs/' . $name );
}
update_post_meta( 76, '_elementor_data', wp_slash( wp_json_encode( $d ) ) );
if ( class_exists( '\Elementor\Plugin' ) ) {
	\Elementor\Plugin::$instance->files_manager->clear_cache();
}
do_action( 'litespeed_purge_all' );
echo "backup: $bk\nfile: " . trailingslashit( $up['baseurl'] ) . 'ausvac-docs/' . $name . ' (' . strlen( $got['pptx'] ) . " bytes)\npost 76: " . count( $edits ) . " edits\ndone\n";
